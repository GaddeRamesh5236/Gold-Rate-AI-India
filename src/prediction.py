import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.tree import DecisionTreeRegressor

from src.preprocessing import create_features

def _build_models():
    models = {
        "Linear Regression": LinearRegression(),
        "Decision Tree": DecisionTreeRegressor(max_depth=5, random_state=42),
        "Random Forest": RandomForestRegressor(
            n_estimators=180, max_depth=10, random_state=42, n_jobs=-1
        ),
        "Gradient Boosting": GradientBoostingRegressor(
            n_estimators=120, learning_rate=0.05, max_depth=3, random_state=42
        ),
    }
    try:
        from xgboost import XGBRegressor
        models["XGBoost"] = XGBRegressor(
            n_estimators=180, learning_rate=0.05, max_depth=4,
            random_state=42, objective="reg:squarederror", n_jobs=-1
        )
    except ImportError:
        pass
    return models

def train_models(data: pd.DataFrame):
    """Train several models using a chronological 80/20 split; return models, metrics, features."""
    featured, features = create_features(data)
    clean = featured.dropna(subset=features + ["target_next_day"]).copy()
    if len(clean) < 60:
        raise ValueError("Not enough clean observations. Select at least one year of market data.")
    X, y = clean[features], clean["target_next_day"]
    split = int(len(clean) * 0.8)
    X_train, X_test = X.iloc[:split], X.iloc[split:]
    y_train, y_test = y.iloc[:split], y.iloc[split:]
    if X_train.empty or X_test.empty:
        raise ValueError("Not enough data for a train/test split.")
    trained, rows = {}, []
    for name, model in _build_models().items():
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        mse = mean_squared_error(y_test, pred)
        trained[name] = model
        rows.append({
            "Model": name,
            "MAE (₹/g)": round(mean_absolute_error(y_test, pred), 3),
            "RMSE (₹/g)": round(mse ** 0.5, 3),
            "R²": round(r2_score(y_test, pred), 4),
        })
    metrics = pd.DataFrame(rows).sort_values("MAE (₹/g)").reset_index(drop=True)
    return trained, metrics, featured

def forecast_next_days(data: pd.DataFrame, model, days: int = 7) -> pd.DataFrame:
    """Recursive forecast. Future FX and USD gold inputs are held at their latest values."""
    featured, features = create_features(data)
    history = featured.dropna(subset=["gold_inr_gram"]).copy()
    if len(history) < 31:
        raise ValueError("At least 31 observations are needed for lag features.")
    history = history.sort_values("date").reset_index(drop=True)
    prices = history["gold_inr_gram"].astype(float).tolist()
    latest = history.iloc[-1]
    gold_usd = float(latest["gold_usd_ounce"])
    usdinr = float(latest["usdinr"])
    next_date = pd.to_datetime(latest["date"])
    results = []
    for _ in range(int(days)):
        next_date = next_date + pd.Timedelta(days=1)
        row = {
            "gold_usd_ounce": gold_usd,
            "usdinr": usdinr,
            "gold_lag_1": prices[-1],
            "gold_lag_7": prices[-7],
            "gold_lag_30": prices[-30],
            "gold_ma_7": sum(prices[-7:]) / 7,
            "gold_ma_30": sum(prices[-30:]) / 30,
            "year": next_date.year,
            "month": next_date.month,
            "day": next_date.day,
            "day_of_week": next_date.dayofweek,
        }
        prediction = max(0.0, float(model.predict(pd.DataFrame([row], columns=features))[0]))
        prices.append(prediction)
        results.append({"date": next_date, "predicted_24k_inr_g": round(prediction, 2)})
    return pd.DataFrame(results)
if __name__ == "__main__":
    from src.data_collection import fetch_market_data

    print("Starting ML Model Training...")

    data = fetch_market_data(period="5y")

    models, metrics, featured = train_models(data)

    print("\nML Model Comparison:")
    print(metrics.to_string(index=False))

    print("\nPrediction model training completed!")