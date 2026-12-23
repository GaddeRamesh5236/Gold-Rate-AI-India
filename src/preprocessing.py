import pandas as pd
from pathlib import Path
from src.data_collection import fetch_market_data

def create_features(data: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    """Create chronological lag, rolling and calendar features for next-day prediction."""
    df = data.copy()
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").reset_index(drop=True)
    df["gold_inr_gram"] = pd.to_numeric(df["gold_inr_gram"], errors="coerce")
    df["gold_usd_ounce"] = pd.to_numeric(df["gold_usd_ounce"], errors="coerce")
    df["usdinr"] = pd.to_numeric(df["usdinr"], errors="coerce")
    for lag in (1, 7, 30):
        df[f"gold_lag_{lag}"] = df["gold_inr_gram"].shift(lag)
    df["gold_ma_7"] = df["gold_inr_gram"].shift(1).rolling(7).mean()
    df["gold_ma_30"] = df["gold_inr_gram"].shift(1).rolling(30).mean()
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month
    df["day"] = df["date"].dt.day
    df["day_of_week"] = df["date"].dt.dayofweek
    df["target_next_day"] = df["gold_inr_gram"].shift(-1)
    features = [
        "gold_usd_ounce", "usdinr", "gold_lag_1", "gold_lag_7", "gold_lag_30",
        "gold_ma_7", "gold_ma_30", "year", "month", "day", "day_of_week"
    ]
    return df, features


if __name__ == "__main__":

    print("Starting Gold Data Preprocessing...")

    
    data = fetch_market_data(period="5y")

    
    processed_data, features = create_features(data)

  
    processed_data = processed_data.dropna(
        subset=features + ["target_next_day"]
    )

    BASE_DIR = Path(__file__).resolve().parent.parent
    DATA_DIR = BASE_DIR / "data"
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    output_file = DATA_DIR / "processed_gold_prices.csv"

    processed_data.to_csv(output_file, index=False)

    print("\nPreprocessing completed successfully!")
    print("Dataset shape:", processed_data.shape)
    print("Features:", features)
    print("Saved file:", output_file)
    print("\nLatest processed records:")
    print(processed_data.tail())
