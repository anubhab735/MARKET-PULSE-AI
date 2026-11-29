"""Company news retrieval and headline sentiment analysis."""

from urllib.parse import quote

import feedparser
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()


def get_stock_news(company_name, market="India", limit=15):
    search_query = f"{company_name} stock news"
    search_query += " India" if str(market).lower() == "india" else " USA"

    url = (
        "https://news.google.com/rss/search?q="
        + quote(search_query)
        + "&hl=en-US&gl=US&ceid=US:en"
    )
    feed = feedparser.parse(url)

    news_list = []
    for entry in feed.entries[: int(limit)]:
        headline = entry.get("title", "No headline")
        description = entry.get("summary", "")
        score = analyzer.polarity_scores(headline + " " + description)["compound"]

        if score >= 0.05:
            label = "Positive"
        elif score <= -0.05:
            label = "Negative"
        else:
            label = "Neutral"

        news_list.append({
            "Headline": headline,
            "Source": entry.get("source", {}).get("title", "Google News"),
            "Published": entry.get("published", "Date unavailable"),
            "Sentiment": label,
            "Score": round(float(score), 3),
            "Link": entry.get("link", ""),
        })

    return pd.DataFrame(
        news_list,
        columns=["Headline", "Source", "Published", "Sentiment", "Score", "Link"],
    )


def get_sentiment_summary(news_df):
    if news_df is None or news_df.empty:
        return {
            "Positive": 0,
            "Negative": 0,
            "Neutral": 0,
            "Total": 0,
            "Average Score": 0.0,
            "Overall Sentiment": "Unavailable",
        }

    positive = int((news_df["Sentiment"] == "Positive").sum())
    negative = int((news_df["Sentiment"] == "Negative").sum())
    neutral = int((news_df["Sentiment"] == "Neutral").sum())
    average_score = float(news_df["Score"].mean())

    if average_score >= 0.05:
        overall = "Positive"
    elif average_score <= -0.05:
        overall = "Negative"
    else:
        overall = "Neutral"

    return {
        "Positive": positive,
        "Negative": negative,
        "Neutral": neutral,
        "Total": int(len(news_df)),
        "Average Score": round(average_score, 3),
        "Overall Sentiment": overall,
    }
