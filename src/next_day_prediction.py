
import pandas as pd

from src.data_collection import fetch_market_data, make_purity_rates
from src.prediction import train_models, forecast_next_days


def predict_next_day():

    print("=" * 50)
    print("   NEXT DAY GOLD PRICE PREDICTION")
    print("=" * 50)

    # 1. Collect historical market data
    print("\n1. Collecting market data...")

    data = fetch_market_data(period="5y")

    print("Data collected successfully!")

    # 2. Train ML models
    print("\n2. Training machine learning models...")

    models, metrics, featured = train_models(data)

    print("\nModel Comparison:")
    print(metrics.to_string(index=False))

    # 3. Select best model using MAE
    best_model_name = metrics.iloc[0]["Model"]
    best_model = models[best_model_name]

    print("\nBest Model:", best_model_name)

    # 4. Predict next day
    print("\n3. Predicting next day gold price...")

    forecast = forecast_next_days(
        data,
        best_model,
        days=1
    )

    predicted_24k = float(
        forecast.iloc[0]["predicted_24k_inr_g"]
    )

    # 5. Calculate purity prices
    rates = make_purity_rates(predicted_24k)

    # 6. Display results
    print("\n" + "=" * 50)
    print("       NEXT DAY PREDICTED GOLD RATES")
    print("=" * 50)

    print("Prediction Date:", forecast.iloc[0]["date"].date())

    print(f"24K Gold: ₹{rates['24K']:,.2f} per gram")
    print(f"22K Gold: ₹{rates['22K']:,.2f} per gram")
    print(f"18K Gold: ₹{rates['18K']:,.2f} per gram")

    print("\nSelected ML Model:", best_model_name)

    # 7. Save prediction
    forecast.to_csv(
        "data/next_day_gold_prediction.csv",
        index=False
    )

    print("\nPrediction saved successfully!")
    print("File: data/next_day_gold_prediction.csv")


if __name__ == "__main__":
    predict_next_day()
