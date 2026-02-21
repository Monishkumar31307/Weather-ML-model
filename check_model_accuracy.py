"""
Weather Model Accuracy Checker
===============================
Trains ARIMA, Random Forest, XGBoost, and (optionally) LSTM models
on weather data, then prints accuracy metrics for each.

Usage:  python check_model_accuracy.py
        python check_model_accuracy.py --city London --country UK
        python check_model_accuracy.py --days 180
"""

import argparse
import warnings
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

warnings.filterwarnings('ignore')

# ── Metrics ──────────────────────────────────────────────────────────────────
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

def calc_metrics(y_true, y_pred):
    mae  = mean_absolute_error(y_true, y_pred)
    mse  = mean_squared_error(y_true, y_pred)
    rmse = np.sqrt(mse)
    r2   = r2_score(y_true, y_pred)
    mask = y_true != 0
    mape = np.mean(np.abs((y_true[mask] - y_pred[mask]) / y_true[mask])) * 100
    return {"MAE": mae, "RMSE": rmse, "MAPE(%)": mape, "R²": r2}


# ── Data helpers ─────────────────────────────────────────────────────────────

def generate_synthetic_data(days=180):
    """Create realistic-looking temperature data with trend + seasonality + noise."""
    np.random.seed(42)
    dates = pd.date_range(end=datetime.now(), periods=days, freq='D')
    day_of_year = dates.dayofyear.values

    # Seasonal component  (peak in summer ≈ day 200)
    seasonal = 15 * np.sin(2 * np.pi * (day_of_year - 80) / 365)
    # Slight upward trend
    trend = np.linspace(0, 1.5, days)
    # Random noise
    noise = np.random.normal(0, 2.5, days)

    temps = 15 + seasonal + trend + noise          # base ≈ 15 °C
    return pd.DataFrame({"date": dates, "temperature": temps})


def fetch_real_data(city, country, api_key, days=90):
    """Try to fetch recent forecast data from OpenWeatherMap (5-day/3-hr).
    Falls back to synthetic data if the request fails."""
    try:
        import requests
        # Current weather as a single anchor point
        url = (f"https://api.openweathermap.org/data/2.5/forecast"
               f"?q={city},{country}&units=metric&appid={api_key}")
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        items = resp.json().get("list", [])

        rows = []
        for item in items:
            dt = datetime.utcfromtimestamp(item["dt"])
            temp = item["main"]["temp"]
            rows.append({"date": dt, "temperature": temp})

        if rows:
            df = pd.DataFrame(rows)
            # Aggregate to daily mean
            df["date"] = df["date"].dt.date
            df = df.groupby("date")["temperature"].mean().reset_index()
            df["date"] = pd.to_datetime(df["date"])
            print(f"  ✓ Fetched {len(df)} days of real forecast data for {city}, {country}")
            # Pad with synthetic history so we have enough data to train
            if len(df) < 30:
                syn = generate_synthetic_data(days)
                # Adjust synthetic baseline to match real mean
                offset = df["temperature"].mean() - syn["temperature"].mean()
                syn["temperature"] += offset
                syn = syn[syn["date"] < df["date"].min()]
                df = pd.concat([syn, df], ignore_index=True)
                print(f"  ✓ Padded with synthetic history → {len(df)} total rows")
            return df
    except Exception as e:
        print(f"  ⚠ Could not fetch real data ({e}). Using synthetic data instead.")
    return None


# ── Feature engineering for tree models ──────────────────────────────────────

def make_features(temps, lookback=7):
    X, y = [], []
    for i in range(lookback, len(temps)):
        window = temps[i - lookback : i]
        feats = [
            np.mean(window),
            np.max(window),
            np.min(window),
            np.std(window),
            np.median(window),
            window[-1],
            window[-1] - window[-2],
        ]
        X.append(feats)
        y.append(temps[i])
    return np.array(X), np.array(y)


# ── Model trainers ───────────────────────────────────────────────────────────

def train_arima(train_temps, test_temps):
    from statsmodels.tsa.arima.model import ARIMA
    model = ARIMA(train_temps, order=(2, 1, 2))
    fit = model.fit()
    preds = fit.forecast(steps=len(test_temps))
    return np.array(preds)


def train_random_forest(X_train, y_train, X_test):
    from sklearn.ensemble import RandomForestRegressor
    rf = RandomForestRegressor(n_estimators=200, max_depth=15, random_state=42, n_jobs=-1)
    rf.fit(X_train, y_train)
    return rf.predict(X_test), rf.feature_importances_


def train_xgboost(X_train, y_train, X_test):
    import xgboost as xgb
    model = xgb.XGBRegressor(
        max_depth=6, learning_rate=0.1, n_estimators=200,
        subsample=0.8, colsample_bytree=0.8, random_state=42
    )
    model.fit(X_train, y_train, verbose=False)
    return model.predict(X_test), model.feature_importances_


def train_lstm(train_temps, test_temps, lookback=7, epochs=50):
    """Optional – only runs if TensorFlow is installed."""
    try:
        import tensorflow as tf
        from sklearn.preprocessing import MinMaxScaler
        tf.get_logger().setLevel('ERROR')
    except ImportError:
        return None

    scaler = MinMaxScaler()
    all_temps = np.concatenate([train_temps, test_temps]).reshape(-1, 1)
    scaler.fit(all_temps)

    scaled_train = scaler.transform(train_temps.reshape(-1, 1)).flatten()
    scaled_test  = scaler.transform(test_temps.reshape(-1, 1)).flatten()

    def make_sequences(data, lb):
        xs, ys = [], []
        for i in range(lb, len(data)):
            xs.append(data[i - lb : i])
            ys.append(data[i])
        return np.array(xs), np.array(ys)

    X_tr, y_tr = make_sequences(scaled_train, lookback)
    X_tr = X_tr.reshape(X_tr.shape[0], X_tr.shape[1], 1)

    model = tf.keras.Sequential([
        tf.keras.layers.LSTM(64, return_sequences=True, input_shape=(lookback, 1)),
        tf.keras.layers.Dropout(0.2),
        tf.keras.layers.LSTM(32),
        tf.keras.layers.Dropout(0.2),
        tf.keras.layers.Dense(1)
    ])
    model.compile(optimizer='adam', loss='mse')
    model.fit(X_tr, y_tr, epochs=epochs, batch_size=16, verbose=0)

    # Predict test set step-by-step
    history = list(scaled_train[-lookback:])
    preds_scaled = []
    for t in scaled_test:
        seq = np.array(history[-lookback:]).reshape(1, lookback, 1)
        p = model.predict(seq, verbose=0)[0, 0]
        preds_scaled.append(p)
        history.append(t)  # teacher-forcing with real value

    preds = scaler.inverse_transform(np.array(preds_scaled).reshape(-1, 1)).flatten()
    return preds


# ── Main routine ─────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Check weather-model accuracy")
    parser.add_argument("--city",    default=None, help="City name for real data")
    parser.add_argument("--country", default=None, help="Country code (e.g. UK)")
    parser.add_argument("--days",    type=int, default=180, help="Days of synthetic data")
    args = parser.parse_args()

    # ── 1.  Prepare data ────────────────────────────────────────────────────
    print("\n╔══════════════════════════════════════════════╗")
    print("║   Weather Model Accuracy Checker  v1.0      ║")
    print("╚══════════════════════════════════════════════╝\n")

    df = None
    if args.city and args.country:
        # Try loading API key from .env
        api_key = None
        try:
            with open(".env") as f:
                for line in f:
                    if "OPENWEATHER_API_KEY" in line:
                        api_key = line.split("=", 1)[1].strip()
        except FileNotFoundError:
            pass
        if api_key:
            df = fetch_real_data(args.city, args.country, api_key, args.days)

    if df is None:
        print("  Generating synthetic temperature data …")
        df = generate_synthetic_data(args.days)
        print(f"  ✓ Generated {len(df)} days of data")

    temps = df["temperature"].values

    # ── 2.  Train/test split (80/20) ────────────────────────────────────────
    split = int(len(temps) * 0.8)
    train_temps = temps[:split]
    test_temps  = temps[split:]
    print(f"\n  Train size: {len(train_temps)}   │   Test size: {len(test_temps)}\n")

    lookback = 7
    X_all, y_all = make_features(temps, lookback)
    X_train, y_train = make_features(train_temps, lookback)

    # We need features aligned with test_temps
    test_start = split - lookback
    X_test = X_all[len(X_train):]
    y_test = y_all[len(X_train):]

    results = {}

    # ── 3.  ARIMA ───────────────────────────────────────────────────────────
    print("  Training ARIMA …", end=" ", flush=True)
    try:
        arima_preds = train_arima(train_temps, test_temps)
        results["ARIMA"] = calc_metrics(test_temps, arima_preds)
        print("✓")
    except Exception as e:
        print(f"✗  ({e})")

    # ── 4.  Random Forest ───────────────────────────────────────────────────
    print("  Training Random Forest …", end=" ", flush=True)
    try:
        rf_preds, rf_importance = train_random_forest(X_train, y_train, X_test)
        results["Random Forest"] = calc_metrics(y_test, rf_preds)
        print("✓")
    except Exception as e:
        print(f"✗  ({e})")

    # ── 5.  XGBoost ─────────────────────────────────────────────────────────
    print("  Training XGBoost …", end=" ", flush=True)
    try:
        xgb_preds, xgb_importance = train_xgboost(X_train, y_train, X_test)
        results["XGBoost"] = calc_metrics(y_test, xgb_preds)
        print("✓")
    except Exception as e:
        print(f"✗  ({e})")

    # ── 6.  LSTM (optional) ─────────────────────────────────────────────────
    print("  Training LSTM …", end=" ", flush=True)
    try:
        lstm_preds = train_lstm(train_temps, test_temps, lookback)
        if lstm_preds is not None:
            results["LSTM"] = calc_metrics(test_temps, lstm_preds)
            print("✓")
        else:
            print("skipped (TensorFlow not installed)")
    except Exception as e:
        print(f"✗  ({e})")

    # ── 7.  Ensemble (average of available models) ──────────────────────────
    all_test_preds = []
    # Align predictions to test_temps length
    for name in ["ARIMA", "LSTM"]:
        if name == "ARIMA" and "ARIMA" in results:
            all_test_preds.append(arima_preds[:len(test_temps)])
        if name == "LSTM" and "LSTM" in results:
            all_test_preds.append(lstm_preds[:len(test_temps)])

    # RF and XGB predict y_test (shorter due to lookback)
    # We skip ensemble of mismatched lengths — use same-length preds only.
    if len(all_test_preds) >= 2:
        ensemble_pred = np.mean(all_test_preds, axis=0)
        results["Ensemble (avg)"] = calc_metrics(test_temps, ensemble_pred)

    # ── 8.  Print report ────────────────────────────────────────────────────
    print("\n" + "═" * 68)
    print(f"  {'Model':<20} {'MAE':>8} {'RMSE':>8} {'MAPE(%)':>9} {'R²':>8}")
    print("─" * 68)

    best_model = None
    best_r2 = -999

    for name, m in results.items():
        flag = ""
        if m["R²"] > best_r2:
            best_r2 = m["R²"]
            best_model = name
        print(f"  {name:<20} {m['MAE']:>8.3f} {m['RMSE']:>8.3f} {m['MAPE(%)']:>8.2f}% {m['R²']:>8.4f}")

    print("─" * 68)
    if best_model:
        print(f"  🏆  Best model: {best_model}  (R² = {best_r2:.4f})")
    print("═" * 68)

    # ── 9.  Metric explanations ─────────────────────────────────────────────
    print("""
  📊  What the metrics mean:
  ─────────────────────────
  MAE   – Mean Absolute Error: average °C a prediction is off.
          Lower is better. < 2 °C is good for daily temperatures.

  RMSE  – Root Mean Squared Error: like MAE but penalises large errors.
          Lower is better.

  MAPE  – Mean Absolute Percentage Error: error as a percentage.
          < 5% is excellent, 5-10% is good, > 10% needs improvement.

  R²    – R-squared: how much variance the model explains.
          1.0 = perfect, > 0.85 = good, < 0.5 = weak.
""")

    # ── 10.  Feature importance (tree models) ───────────────────────────────
    feature_names = ["Mean", "Max", "Min", "StdDev", "Median", "Last", "Delta"]
    if "Random Forest" in results:
        print("  🌳  Random Forest feature importance:")
        for fn, imp in sorted(zip(feature_names, rf_importance), key=lambda x: -x[1]):
            bar = "█" * int(imp * 40)
            print(f"       {fn:<10} {imp:.3f}  {bar}")
        print()

    if "XGBoost" in results:
        print("  ⚡  XGBoost feature importance:")
        for fn, imp in sorted(zip(feature_names, xgb_importance), key=lambda x: -x[1]):
            bar = "█" * int(imp * 40)
            print(f"       {fn:<10} {imp:.3f}  {bar}")
        print()


if __name__ == "__main__":
    main()
