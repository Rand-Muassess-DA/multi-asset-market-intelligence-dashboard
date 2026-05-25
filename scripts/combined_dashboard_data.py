import time
from datetime import datetime, timedelta

import requests
import pandas as pd
import yfinance as yf
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


API_KEY = "YOUR_NEWSAPI_KEY"

TICKERS = {
    "TSLA": "Tesla OR TSLA",
    "NVDA": "Nvidia OR NVDA",
    "AAPL": "Apple OR AAPL",
    "MSFT": "Microsoft OR MSFT"
}

DAYS_BACK = 30
PAGE_SIZE = 100


def get_sentiment_label(score):
    if score >= 0.05:
        return "Positive"
    elif score <= -0.05:
        return "Negative"
    else:
        return "Neutral"


def download_stock_data(ticker):
    print(f"Downloading stock data for {ticker}...")

    df = yf.download(ticker, period=f"{DAYS_BACK}d", auto_adjust=False)

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df = df.reset_index()

    if "Date" not in df.columns:
        df = df.rename(columns={"index": "Date"})

    df["Date"] = pd.to_datetime(df["Date"]).dt.date
    df["Ticker"] = ticker

    df["Daily_Return"] = df["Close"].pct_change()
    df["Volatility_7D"] = df["Daily_Return"].rolling(7).std()

    return df


def download_news_data(ticker, query):
    print(f"Downloading news data for {ticker}...")

    analyzer = SentimentIntensityAnalyzer()
    articles = []

    to_date = datetime.today().date()
    from_date = to_date - timedelta(days=DAYS_BACK)

    url = "https://newsapi.org/v2/everything"

    for page in range(1, 3):
        params = {
            "q": query,
            "language": "en",
            "from": from_date.isoformat(),
            "to": to_date.isoformat(),
            "sortBy": "publishedAt",
            "pageSize": PAGE_SIZE,
            "page": page,
            "apiKey": API_KEY
        }

        response = requests.get(url, params=params)
        data = response.json()

        if data.get("status") != "ok":
            print(f"NewsAPI error for {ticker}:")
            print(data)
            break

        current_articles = data.get("articles", [])

        if not current_articles:
            break

        for article in current_articles:
            title = article.get("title", "")
            description = article.get("description", "")
            source = article.get("source", {}).get("name", "")
            published_at = article.get("publishedAt", "")

            if title and published_at:
                full_text = f"{title}. {description or ''}"
                sentiment = analyzer.polarity_scores(full_text)
                compound = sentiment["compound"]

                articles.append({
                    "Date": pd.to_datetime(published_at).date(),
                    "Ticker": ticker,
                    "Source": source,
                    "Headline": title,
                    "Description": description,
                    "Sentiment_Score": compound,
                    "Sentiment_Label": get_sentiment_label(compound),
                    "Positive": sentiment["pos"],
                    "Neutral": sentiment["neu"],
                    "Negative": sentiment["neg"]
                })

        time.sleep(1)

    return pd.DataFrame(articles)


all_stock_data = []
all_news_data = []

for ticker, query in TICKERS.items():
    stock_df = download_stock_data(ticker)
    news_df = download_news_data(ticker, query)

    all_stock_data.append(stock_df)
    all_news_data.append(news_df)

stock_data = pd.concat(all_stock_data, ignore_index=True)
news_data = pd.concat(all_news_data, ignore_index=True)

if news_data.empty:
    print("No news articles found. Check your API key or NewsAPI limits.")
    input("Press Enter to exit...")
    raise SystemExit

print("Aggregating daily sentiment...")

daily_sentiment = news_data.groupby(["Date", "Ticker"]).agg(
    Avg_Sentiment=("Sentiment_Score", "mean"),
    News_Count=("Headline", "count"),
    Positive_News=("Sentiment_Label", lambda x: (x == "Positive").sum()),
    Neutral_News=("Sentiment_Label", lambda x: (x == "Neutral").sum()),
    Negative_News=("Sentiment_Label", lambda x: (x == "Negative").sum())
).reset_index()

print("Combining stock and sentiment data...")

final_data = stock_data.merge(
    daily_sentiment,
    on=["Date", "Ticker"],
    how="left"
)

sentiment_cols = [
    "Avg_Sentiment",
    "News_Count",
    "Positive_News",
    "Neutral_News",
    "Negative_News"
]

final_data[sentiment_cols] = final_data[sentiment_cols].fillna(0)

print("Saving CSV files...")

final_data.to_csv("final_dashboard_data.csv", index=False)
news_data.to_csv("news_sentiment_data.csv", index=False)

print("Done.")
print("Created: final_dashboard_data.csv")
print("Created: news_sentiment_data.csv")
print(f"Stock rows: {len(final_data)}")
print(f"News rows: {len(news_data)}")
print("Tickers:", ", ".join(TICKERS.keys()))

input("Press Enter to exit...")