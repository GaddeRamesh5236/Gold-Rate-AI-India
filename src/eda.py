from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

from src.data_collection import fetch_market_data

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "data" / "eda_charts"

def perform_eda():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df = fetch_market_data("5y")
    print(df.info())
    print(df[["gold_inr_gram", "gold_usd_ounce", "usdinr"]].describe())
    plots = [
        ("gold_price_trend.png", "Gold price trend", "date", "gold_inr_gram", "₹ per gram"),
        ("usd_gold_trend.png", "Gold USD per troy ounce", "date", "gold_usd_ounce", "USD/ounce"),
        ("usdinr_trend.png", "USD/INR exchange rate", "date", "usdinr", "INR per USD"),
    ]
    for filename, title, x, y, ylabel in plots:
        fig, ax = plt.subplots(figsize=(11, 5))
        ax.plot(df[x], df[y])
        ax.set(title=title, xlabel="Date", ylabel=ylabel)
        fig.tight_layout()
        fig.savefig(OUTPUT_DIR / filename, dpi=150)
        plt.close(fig)
    print(f"EDA charts saved to: {OUTPUT_DIR}")

if __name__ == "__main__":
    perform_eda()
