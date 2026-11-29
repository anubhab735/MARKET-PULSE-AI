"""Experimental historical-price prediction model."""

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor


def predict_stock_price(data, days=7):
    if data is None or data.empty or "Close" not in data.columns:
        raise ValueError("Valid historical closing-price data is required.")

    days = int(days)
    if days < 1 or days > 30:
        raise ValueError("Prediction days must be between 1 and 30.")

    if len(data) < 60:
        raise ValueError("At least 60 historical data points are required.")

    df = data[["Close"]].copy()
    for lag in range(1, 6):
        df[f"Lag_{lag}"] = df["Close"].shift(lag)
    df = df.dropna()

    if len(df) < 30:
        raise ValueError("Not enough rows remain to train the prediction model.")

    X = df[[f"Lag_{lag}" for lag in range(1, 6)]]
    y = df["Close"]

    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42,
        max_depth=5,
    )
    model.fit(X, y)

    recent_prices = data["Close"].dropna().tail(5).astype(float).tolist()
    predictions = []

    for _ in range(days):
        features = pd.DataFrame(
            [recent_prices[::-1]],
            columns=[f"Lag_{lag}" for lag in range(1, 6)],
        )
        predicted_price = float(model.predict(features)[0])
        predictions.append(predicted_price)
        recent_prices.append(predicted_price)
        recent_prices.pop(0)

    last_date = pd.Timestamp(data.index[-1])
    future_dates = pd.bdate_range(
        start=last_date.normalize() + pd.Timedelta(days=1),
        periods=days,
    )

    return pd.DataFrame({
        "Date": future_dates,
        "Predicted Price": predictions,
    })
