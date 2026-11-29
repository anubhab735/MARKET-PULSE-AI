"""Build a combined educational stock research report."""


def generate_research_report(
    company_name,
    historical_data,
    research_news,
    research_sentiment,
    research_risk,
):
    lines = [
        f"MARKETPULSE AI - COMPANY RESEARCH REPORT",
        f"Company: {company_name}",
        "",
        "IMPORTANT: This is an educational summary of historical data and available news.",
        "It is not a recommendation to buy, sell or hold any security.",
        "",
        "1. HISTORICAL PRICE OVERVIEW",
    ]

    if historical_data is not None and not historical_data.empty and "Close" in historical_data:
        closes = historical_data["Close"].dropna()
        if not closes.empty:
            first_price = float(closes.iloc[0])
            last_price = float(closes.iloc[-1])
            change = last_price - first_price
            change_pct = (change / first_price * 100) if first_price else 0.0
            lines.extend([
                f"First closing price in selected period: {first_price:.2f}",
                f"Latest closing price: {last_price:.2f}",
                f"Change over selected period: {change:.2f} ({change_pct:.2f}%)",
                f"Number of available closing-price observations: {len(closes)}",
            ])
        else:
            lines.append("Closing-price observations were unavailable.")
    else:
        lines.append("Historical price data was unavailable.")

    lines.extend(["", "2. NEWS SENTIMENT SUMMARY", str(research_sentiment)])

    lines.extend(["", "3. RECENT NEWS HEADLINES"])
    if research_news is not None and not research_news.empty:
        for index, row in research_news.head(10).iterrows():
            headline = str(row.get("Headline", "Headline unavailable"))
            sentiment = str(row.get("Sentiment", "Not classified"))
            lines.append(f"- {headline} [{sentiment}]")
    else:
        lines.append("No news articles were available during this analysis.")

    lines.extend(["", "4. HISTORICAL RISK MEASUREMENTS"])
    if isinstance(research_risk, dict):
        for key in (
            "Risk Level",
            "Annualized Volatility (%)",
            "Maximum Drawdown (%)",
            "Estimated Daily VaR 95 (%)",
            "Explanation",
        ):
            if key in research_risk:
                lines.append(f"{key}: {research_risk[key]}")
    else:
        lines.append("Risk measurements were unavailable.")

    lines.extend([
        "",
        "5. INTERPRETATION AND LIMITATIONS",
        "Historical price movements do not predict future performance.",
        "News sentiment and keyword-based emotion indicators can be incomplete or misleading.",
        "The risk measurements describe the selected historical period only.",
        "MarketPulse AI predictions and summaries are experimental and may be inaccurate.",
        "Do your own research and discuss financial decisions with a qualified adult or professional.",
    ])

    return "\n".join(lines)
