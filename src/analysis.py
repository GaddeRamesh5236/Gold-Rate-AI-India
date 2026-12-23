import pandas as pd

def summarize(data: pd.DataFrame) -> dict:
    prices = pd.to_numeric(data["gold_inr_gram"], errors="coerce").dropna()
    if prices.empty:
        raise ValueError("No valid gold price observations to summarize.")
    first_price = float(prices.iloc[0])
    latest_price = float(prices.iloc[-1])
    change = latest_price - first_price
    return {
        "observations": int(prices.size),
        "average_inr_g": float(prices.mean()),
        "minimum_inr_g": float(prices.min()),
        "maximum_inr_g": float(prices.max()),
        "change_inr_g": float(change),
        "change_pct": float(change / first_price * 100) if first_price else 0.0,
    }

if __name__ == "__main__":

    from src.data_collection import fetch_market_data

    print("Starting Gold Price Analysis...")

    # Collect historical data
    data = fetch_market_data(period="1y")

    # Perform analysis
    result = summarize(data)

    # Display results
    print("\nGold Price Analysis Results:")

    for key, value in result.items():
        print(f"{key}: {value:,.2f}" if isinstance(value, float)
              else f"{key}: {value}")

    print("\nAnalysis Completed Successfully!")
