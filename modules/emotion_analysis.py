"""Keyword-based emotion indicators from financial-news headlines."""

import re

import pandas as pd

EMOTION_WORDS = {
    "Joy": ["success", "profit", "growth", "gain", "strong", "excellent", "positive", "record", "surge", "rise", "improve", "breakthrough", "win", "recovery", "boost", "benefit"],
    "Trust": ["trust", "confidence", "reliable", "stable", "secure", "support", "partnership", "approved", "agreement", "invest", "commitment", "strong"],
    "Fear": ["risk", "crisis", "uncertain", "warning", "threat", "concern", "fear", "crash", "collapse", "weakness", "danger", "volatile"],
    "Anger": ["fraud", "scandal", "lawsuit", "protest", "angry", "dispute", "accusation", "corruption", "controversy", "complaint"],
    "Sadness": ["loss", "decline", "fall", "failure", "bankruptcy", "layoff", "shutdown", "disappointing", "recession", "drop", "negative", "decrease"],
    "Surprise": ["unexpected", "surprise", "sudden", "shocking", "unprecedented", "breakthrough", "unexpectedly", "record"],
    "Disgust": ["scam", "fraud", "corruption", "misconduct", "cheating", "abuse", "illegal", "manipulation"],
    "Anticipation": ["future", "expected", "forecast", "upcoming", "launch", "plan", "target", "opportunity", "potential", "outlook", "expansion"],
}


def analyze_emotions(news_df):
    if news_df is None or news_df.empty:
        return pd.DataFrame(columns=["Headline", *EMOTION_WORDS.keys(), "Total Emotion Words"])

    results = []
    for _, article in news_df.iterrows():
        headline = str(article.get("Headline", ""))
        words = re.findall(r"\b[a-zA-Z]+\b", headline.lower())
        word_set = set(words)

        row = {"Headline": headline}
        for emotion, keywords in EMOTION_WORDS.items():
            row[emotion] = sum(1 for keyword in keywords if keyword in word_set)

        row["Total Emotion Words"] = sum(row[name] for name in EMOTION_WORDS)
        results.append(row)

    return pd.DataFrame(results)


def get_emotion_summary(emotion_df):
    if emotion_df is None or emotion_df.empty:
        return {"Dominant Emotion": "No news available", "Emotion Scores": {}}

    emotion_columns = list(EMOTION_WORDS.keys())
    totals = emotion_df[emotion_columns].sum()
    dominant = totals.idxmax() if totals.sum() > 0 else "No clear emotion"

    return {
        "Dominant Emotion": dominant,
        "Emotion Scores": {key: int(value) for key, value in totals.items()},
    }
