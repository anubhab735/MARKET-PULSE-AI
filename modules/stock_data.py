"""Stock data loading and Yahoo Finance history retrieval for MarketPulse AI."""

from pathlib import Path

import pandas as pd
import yfinance as yf

DATA_FOLDER = Path(__file__).resolve().parent.parent / "data"

# Used only if the 500-company CSV files have not yet been uploaded to GitHub.
# Upload data/india_stocks.csv and data/usa_stocks.csv to restore the full lists.
FALLBACK_COMPANIES = {
    "india": [
        ("Reliance Industries", "RELIANCE.NS"),
        ("Tata Consultancy Services", "TCS.NS"),
        ("HDFC Bank", "HDFCBANK.NS"),
        ("ICICI Bank", "ICICIBANK.NS"),
        ("Infosys", "INFY.NS"),
        ("State Bank of India", "SBIN.NS"),
        ("ITC", "ITC.NS"),
        ("Bharti Airtel", "BHARTIARTL.NS"),
        ("Larsen & Toubro", "LT.NS"),
        ("Hindustan Unilever", "HINDUNILVR.NS"),
    ],
    "usa": [
        ("Apple", "AAPL"),
        ("Microsoft", "MSFT"),
        ("Alphabet", "GOOGL"),
        ("Amazon", "AMZN"),
        ("NVIDIA", "NVDA"),
        ("Meta Platforms", "META"),
        ("Tesla", "TSLA"),
        ("Berkshire Hathaway", "BRK-B"),
        ("JPMorgan Chase", "JPM"),
        ("Walmart", "WMT"),
    ],
}


def _market_key(market):
    value = str(market).strip().lower()
    if value in ("india", "indian", "nse", "bse"):
        return "india"
    if value in ("usa", "us", "united states", "nasdaq", "nyse"):
        return "usa"
    raise ValueError("Market must be India or USA.")


def _load_company_table(market):
    key = _market_key(market)
    filename = "india_stocks.csv" if key == "india" else "usa_stocks.csv"
    csv_path = DATA_FOLDER / filename

    if csv_path.exists():
        companies = pd.read_csv(csv_path)
        companies.columns = companies.columns.astype(str).str.strip()

        required = {"Company", "YahooTicker"}
        missing = required.difference(companies.columns)
        if missing:
            raise ValueError(
                f"{filename} is missing required columns: {', '.join(sorted(missing))}"
            )

        return companies.dropna(subset=["Company", "YahooTicker"])

    # Small built-in list keeps the app usable until the full CSV is uploaded.
    return pd.DataFrame(
        FALLBACK_COMPANIES[key],
        columns=["Company", "YahooTicker"],
    )


def load_indian_companies():
    return _load_company_table("India")


def load_us_companies():
    return _load_company_table("USA")


def get_company_options(market):
    companies = _load_company_table(market)
    return companies["Company"].astype(str).drop_duplicates().tolist()


def get_stock_data(company_name, period="1y", market=None):
    if market is None:
        markets = ("India", "USA")
    else:
        markets = (market,)

    match = None
    for selected_market in markets:
        companies = _load_company_table(selected_market)
        found = companies[
            companies["Company"].astype(str).str.strip()
            == str(company_name).strip()
        ]
        if not found.empty:
            match = found.iloc[0]
            break

    if match is None:
        raise ValueError(
            f"Company '{company_name}' was not found in the {market or 'available'} company list."
        )

    ticker = str(match["YahooTicker"]).strip()
    if not ticker:
        raise ValueError(f"No Yahoo Finance ticker is configured for {company_name}.")

    data = yf.Ticker(ticker).history(period=period, auto_adjust=False)

    if data is None or data.empty:
        raise ValueError(
            f"No historical prices were returned for {company_name} ({ticker}). "
            "The ticker may be unavailable or the data provider may be temporarily unavailable."
        )

    # yfinance normally returns a DatetimeIndex and standard OHLCV columns.
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    required_columns = ["Open", "High", "Low", "Close", "Volume"]
    missing_columns = [column for column in required_columns if column not in data.columns]
    if missing_columns:
        raise ValueError(
            "Yahoo Finance data is missing columns: " + ", ".join(missing_columns)
        )

    data = data[required_columns].dropna(subset=["Close"])
    data.index.name = "Date"
    return data
