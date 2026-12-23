
from __future__ import annotations

import time
import pandas as pd
import yfinance as yf

TROY_OUNCE_GRAMS = 31.1034768


def _close_series(raw: pd.DataFrame, ticker: str) -> pd.Series:
    """Extract closing prices from Yahoo Finance data."""

    if raw is None or raw.empty:
        raise ValueError(f"No market data received for {ticker}.")

    if isinstance(raw.columns, pd.MultiIndex):
        close = None

        for level in range(raw.columns.nlevels):
            if "Close" in raw.columns.get_level_values(level):
                close = raw.xs("Close", axis=1, level=level)
                break

        if close is None:
            raise ValueError(f"Close price column missing for {ticker}.")

    else:
        if "Close" not in raw.columns:
            raise ValueError(f"Close price column missing for {ticker}.")
        close = raw["Close"]

    if isinstance(close, pd.DataFrame):
        if ticker in close.columns:
            close = close[ticker]
        elif len(close.columns) == 1:
            close = close.iloc[:, 0]
        else:
            raise ValueError(f"Cannot identify {ticker} closing prices.")

    close = pd.to_numeric(close, errors="coerce").dropna()

    if close.empty:
        raise ValueError(f"No valid closing prices for {ticker}.")

    return close.rename(ticker)


def _download_market_data(ticker: str, period: str) -> pd.Series:
    """Download market data with retry handling."""

    last_error = None

    for attempt in range(1, 4):
        try:
            raw = yf.download(
                ticker,
                period=period,
                interval="1d",
                auto_adjust=True,
                progress=False,
                threads=False,
                timeout=20
            )

            return _close_series(raw, ticker)

        except Exception as exc:
            last_error = exc
            print(
                f"Download attempt {attempt}/3 failed for "
                f"{ticker}: {exc}"
            )

            if attempt < 3:
                time.sleep(2)

    raise RuntimeError(
        f"Unable to download {ticker} after 3 attempts. "
        f"Last error: {last_error}"
    )


def fetch_market_data(period: str = "5y") -> pd.DataFrame:
    """
    Fetch COMEX gold and USD/INR data.
    Convert gold USD per troy ounce into indicative INR per gram.
    """

    allowed_periods = ["1y", "2y", "5y", "10y"]

    if period not in allowed_periods:
        raise ValueError(f"Unsupported period: {period}")

    gold = _download_market_data("GC=F", period)
    fx = _download_market_data("USDINR=X", period)

    df = pd.concat(
        [gold, fx],
        axis=1,
        join="inner"
    ).dropna()

    df = df.sort_index()

    if df.empty:
        raise ValueError(
            "Gold and USD/INR data have no overlapping dates."
        )

    df.index = pd.to_datetime(df.index)

    if df.index.tz is not None:
        df.index = df.index.tz_convert(None)

    df.index.name = "date"

    df["gold_inr_gram"] = (
        df["GC=F"] * df["USDINR=X"] / TROY_OUNCE_GRAMS
    )

    df = df.rename(
        columns={
            "GC=F": "gold_usd_ounce",
            "USDINR=X": "usdinr"
        }
    )

    return df.reset_index()


def make_purity_rates(gold_inr_gram: float) -> dict:
    """Calculate indicative gold values by purity."""

    return {
        "24K": float(gold_inr_gram),
        "22K": float(gold_inr_gram) * 22 / 24,
        "18K": float(gold_inr_gram) * 18 / 24
    }


if __name__ == "__main__":

    print("Downloading Gold Market Data...")

    try:
        frame = fetch_market_data("5y")

        print("\nLatest Market Data:")
        print(frame.tail())

        latest = frame.iloc[-1]

        print("\nLatest Gold Rates:")

        print(
            make_purity_rates(
                latest["gold_inr_gram"]
            )
        )

        frame.to_csv(
            "data/gold_market_data.csv",
            index=False
        )

        print("\nGold market data saved successfully!")

    except Exception as exc:
        print(f"\nMarket data error: {exc}")
