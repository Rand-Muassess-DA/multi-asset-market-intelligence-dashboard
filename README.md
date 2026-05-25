# Multi-Asset Market Intelligence Dashboard

## Overview
This project is an end-to-end business intelligence solution that analyzes stock market price action alongside financial news sentiment across multiple assets.

The dashboard combines Python-based data engineering, sentiment analysis, and Power BI dashboard development to create an executive-style market intelligence platform.

Covered assets:
- Tesla (TSLA)
- Nvidia (NVDA)
- Apple (AAPL)
- Microsoft (MSFT)

---

## Business Problem
Investors and analysts often view market price movement separately from news sentiment.

This project bridges that gap by combining:
- historical stock performance
- media sentiment analysis
- article volume trends
- source intelligence

The goal is to provide a unified market intelligence dashboard for decision-making.

---

## Tech Stack
**Data Collection & Processing**
- Python
- pandas
- requests
- yfinance
- VaderSentiment

**Analytics & Visualization**
- Power BI
- Power Query
- DAX

---

## Dashboard Pages

### 1. Executive Overview
Includes:
- Latest Close Price
- Average News Sentiment
- Total News Articles
- Market Signal
- Sentiment Breakdown
- Media Sentiment Index
- Closing Price Trend

---

### 2. Sentiment Intelligence Analytics
Includes:
- Positive / Negative / Neutral Article Counts
- Sentiment Trend Over Time
- Top News Sources
- Most Active News Source

---

## Data Pipeline
1. Pull stock market data using Yahoo Finance
2. Pull financial news articles using NewsAPI
3. Perform sentiment scoring using VaderSentiment
4. Aggregate daily sentiment metrics
5. Merge stock + sentiment datasets
6. Load into Power BI
7. Build interactive dashboards

---

## Repository Structure
```text
dashboard/
data/
scripts/
screenshots/
README.md
requirements.txt
.gitignore
```

---

## Screenshots

### Executive Overview
![Executive Overview](screenshots/executive_overview.png)

### Sentiment Analytics
![Sentiment Analytics](screenshots/sentiment_analytics.png)

---

## Future Improvements
- live API refresh pipeline
- automated scheduled refresh
- broader asset coverage
- advanced predictive analytics