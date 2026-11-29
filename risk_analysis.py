import pandas as pd
import numpy as np


def analyze_risk(data):

    if data is None or data.empty:
        raise ValueError("No stock data available.")

    if "Close" not in data.columns:
        raise ValueError("Closing price data is missing.")

    prices = data["Close"].dropna()

    if len(prices) < 30:
        raise ValueError(
            "At least 30 days of stock data are required."
        )

    # Calculate daily percentage returns
    daily_returns = prices.pct_change().dropna()

    # Annualized volatility
    volatility = daily_returns.std() * np.sqrt(252) * 100

    # Calculate maximum drawdown
    running_peak = prices.cummax()
    drawdowns = (prices / running_peak - 1) * 100
    max_drawdown = abs(drawdowns.min())

    # Historical estimate of a bad daily return
    daily_var = max(
        0,
        -daily_returns.quantile(0.05) * 100
    )

    # Simple educational risk classification
    if volatility < 15:
        risk_level = "Low"
        explanation = (
            "Historical price fluctuations have been relatively low."
        )
    elif volatility < 30:
        risk_level = "Moderate"
        explanation = (
            "Historical price fluctuations have been moderate."
        )
    else:
        risk_level = "High"
        explanation = (
            "Historical price fluctuations have been relatively high."
        )

    return {
        "Risk Level": risk_level,
        "Annualized Volatility (%)": round(volatility, 2),
        "Maximum Drawdown (%)": round(max_drawdown, 2),
        "Estimated Daily VaR 95 (%)": round(daily_var, 2),
        "Explanation": explanation
    }
