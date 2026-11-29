"""Historical volatility, drawdown and value-at-risk measurements."""

import numpy as np


def analyze_risk(data):
    if data is None or data.empty:
        raise ValueError("No stock data available.")
    if "Close" not in data.columns:
        raise ValueError("Closing price data is missing.")

    prices = data["Close"].dropna()
    if len(prices) < 30:
        raise ValueError("At least 30 historical closing prices are required.")

    daily_returns = prices.pct_change().dropna()
    volatility = float(daily_returns.std() * np.sqrt(252) * 100)

    running_peak = prices.cummax()
    drawdowns = (prices / running_peak - 1) * 100
    max_drawdown = float(abs(drawdowns.min()))

    daily_var = float(max(0, -daily_returns.quantile(0.05) * 100))

    if volatility < 15:
        risk_level = "Low"
        explanation = "Historical price fluctuations have been relatively low."
    elif volatility < 30:
        risk_level = "Moderate"
        explanation = "Historical price fluctuations have been moderate."
    else:
        risk_level = "High"
        explanation = "Historical price fluctuations have been relatively high."

    return {
        "Risk Level": risk_level,
        "Annualized Volatility (%)": round(volatility, 2),
        "Maximum Drawdown (%)": round(max_drawdown, 2),
        "Estimated Daily VaR 95 (%)": round(daily_var, 2),
        "Explanation": explanation,
    }
