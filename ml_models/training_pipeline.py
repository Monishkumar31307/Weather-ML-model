import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import sys
sys.path.append('../backend')

from ml_models.temperature_predictor import LSTMTemperaturePredictor, detect_anomalies
from ml_models.advanced_models import (
    ARIMAPredictor, RandomForestWeatherPredictor, 
    XGBoostWeatherPredictor, MultiModelEnsemble
)
from backend.utils import prepare_time_series_data, normalize_data, calculate_metrics
import warnings
warnings.filterwarnings('ignore')

def generate_sample_data(days=90):
    """Generate synthetic temperature data for testing"""
    dates = pd.date_range(end=datetime.now(), periods=days, freq='D')
    
    # Create realistic temperature patterns
    base_temp = 15 + 10 * np.sin(np.arange(days) * 2 * np.pi / 365)
    noise = np.random.normal(0, 1, days)
    temperatures = base_temp + noise
    
    return pd.DataFrame({
        'timestamp': dates,
        'temp_current': temperatures
    })

def train_all_models(data):
    """Train all ML models on weather data"""
    
    print("=" * 60)
    print("🤖 TRAINING MACHINE LEARNING MODELS")
    print("=" * 60)
    
    temperatures = data['temp_current'].values
    
    # Split data
    train_size = int(len(temperatures) * 0.8)
    train_data = temperatures[:train_size]
    test_data = temperatures[train_size:]
    
    results = {}
    
    # 1. LSTM Training
    print("\n1️⃣ Training LSTM Model...")
    try:
        lstm = LSTMTemperaturePredictor(lookback=7, forecast_days=7)
        X_train, y_train = lstm.prepare_data(train_data)
        
        if len(X_train) > 0:
            lstm.build_model((X_train.shape[1], X_train.shape[2]))
            history = lstm.train(X_train, y_train, epochs=50, batch_size=16, validation_split=0.2)
            
            # Test LSTM
            X_test, y_test = lstm.prepare_data(test_data)
            if len(X_test) > 0:
                lstm_metrics = lstm.evaluate(X_test, y_test)
                results['LSTM'] = lstm_metrics
                print(f"   ✓ LSTM trained successfully")
                print(f"     MAE: {lstm_metrics['mae']:.4f}, RMSE: {lstm_metrics['rmse']:.4f}")
    except Exception as e:
        print(f"   ✗ LSTM training failed: {e}")
    
    # 2. ARIMA Training
    print("\n2️⃣ Training ARIMA Model...")
    try:
        arima = ARIMAPredictor(order=(1, 1, 1), seasonal_order=(1, 1, 1, 7))
        arima.fit(train_data)
        
        # Get ARIMA performance
        arima_forecast = arima.predict(steps=len(test_data))
        arima_metrics = calculate_metrics(test_data, arima_forecast[:len(test_data)])
        results['ARIMA'] = arima_metrics
        print(f"   ✓ ARIMA trained successfully")
        print(f"     MAE: {arima_metrics['mae']:.4f}, RMSE: {arima_metrics['rmse']:.4f}")
    except Exception as e:
        print(f"   ✗ ARIMA training failed: {e}")
    
    # 3. Random Forest Training
    print("\n3️⃣ Training Random Forest Model...")
    try:
        rf = RandomForestWeatherPredictor(n_estimators=100)
        X_rf, y_rf = rf.prepare_features(train_data, lookback=7)
        
        if len(X_rf) > 0:
            rf.train(X_rf, y_rf)
            
            # Test RF
            X_test_rf, y_test_rf = rf.prepare_features(test_data, lookback=7)
            if len(X_test_rf) > 0:
                rf_metrics = rf.evaluate(X_test_rf, y_test_rf)
                results['RandomForest'] = rf_metrics
                print(f"   ✓ Random Forest trained successfully")
                print(f"     MAE: {rf_metrics['mae']:.4f}, RMSE: {rf_metrics['rmse']:.4f}")
    except Exception as e:
        print(f"   ✗ Random Forest training failed: {e}")
    
    # 4. XGBoost Training
    print("\n4️⃣ Training XGBoost Model...")
    try:
        xgb = XGBoostWeatherPredictor(max_depth=7, learning_rate=0.1)
        X_xgb, y_xgb = xgb.prepare_features(train_data, lookback=7)
        
        if len(X_xgb) > 0:
            xgb.train(X_xgb, y_xgb)
            
            # Test XGBoost
            X_test_xgb, y_test_xgb = xgb.prepare_features(test_data, lookback=7)
            if len(X_test_xgb) > 0:
                xgb_metrics = xgb.evaluate(X_test_xgb, y_test_xgb)
                results['XGBoost'] = xgb_metrics
                print(f"   ✓ XGBoost trained successfully")
                print(f"     MAE: {xgb_metrics['mae']:.4f}, RMSE: {xgb_metrics['rmse']:.4f}")
    except Exception as e:
        print(f"   ✗ XGBoost training failed: {e}")
    
    return results

def detect_temperature_anomalies(data):
    """Detect anomalies in temperature data"""
    
    print("\n" + "=" * 60)
    print("⚠️ ANOMALY DETECTION")
    print("=" * 60)
    
    temperatures = data['temp_current'].values
    
    methods = {
        'Z-Score': ('zscore', 3),
        'IQR': ('iqr', None),
        'Isolation Forest': ('isolation_forest', None)
    }
    
    for method_name, (method, threshold) in methods.items():
        print(f"\n{method_name} Method:")
        try:
            if method == 'zscore':
                anomalies, scores = detect_anomalies(temperatures, method=method, threshold=threshold)
            else:
                anomalies, scores = detect_anomalies(temperatures, method=method)
            
            anomaly_count = np.sum(anomalies)
            anomaly_rate = (anomaly_count / len(temperatures)) * 100
            
            print(f"  ✓ Detected {anomaly_count} anomalies ({anomaly_rate:.2f}%)")
            
            # Show top anomalies
            top_anomaly_indices = np.argsort(scores)[-3:]
            print(f"  Top anomalies:")
            for idx in reversed(top_anomaly_indices):
                if anomalies[idx]:
                    date = data['timestamp'].iloc[idx]
                    temp = temperatures[idx]
                    score = scores[idx]
                    print(f"    • {date.strftime('%Y-%m-%d')}: {temp:.1f}°C (score: {score:.3f})")
        except Exception as e:
            print(f"  ✗ Error: {e}")

def analyze_results(results):
    """Analyze and compare model performance"""
    
    print("\n" + "=" * 60)
    print("📊 MODEL PERFORMANCE COMPARISON")
    print("=" * 60)
    
    if not results:
        print("No results to compare")
        return
    
    # Create comparison dataframe
    df = pd.DataFrame(results).T
    
    print("\nMetrics Comparison:")
    print(df.round(4))
    
    # Find best model
    if 'rmse' in df.columns:
        best_model = df['rmse'].idxmin()
        print(f"\n🏆 Best Model (by RMSE): {best_model}")
        print(f"   RMSE: {df.loc[best_model, 'rmse']:.4f}")
        print(f"   MAE: {df.loc[best_model, 'mae']:.4f}")
        print(f"   MAPE: {df.loc[best_model, 'mape']:.2f}%")
        print(f"   R²: {df.loc[best_model, 'r2']:.4f}")
    
    # Recommendations
    print("\n💡 Recommendations:")
    print("  • Use ensemble of all models for best results")
    print("  • LSTM captures non-linear patterns well")
    print("  • ARIMA good for trend-based predictions")
    print("  • Consider individual model reliability")

def main():
    """Main training pipeline"""
    
    print("\n" + "🌍" * 15)
    print("Global Temperature Intelligence - Model Training")
    print("🌍" * 15 + "\n")
    
    # Generate sample data
    print("📊 Generating sample training data...")
    data = generate_sample_data(days=90)
    print(f"✓ Generated {len(data)} days of temperature data")
    print(f"  Temperature range: {data['temp_current'].min():.1f}°C to {data['temp_current'].max():.1f}°C")
    
    # Train all models
    results = train_all_models(data)
    
    # Detect anomalies
    detect_temperature_anomalies(data)
    
    # Analyze results
    analyze_results(results)
    
    # Summary
    print("\n" + "=" * 60)
    print("✅ TRAINING COMPLETE")
    print("=" * 60)
    print("""
📁 Model Files:
   • LSTM: ml_models/trained_models/lstm_model.h5
   • Scaler: ml_models/trained_models/scaler.pkl
   
🚀 Next Steps:
   1. Deploy models to backend: python backend/app.py
   2. Start frontend: npm start (in frontend/)
   3. Access dashboard: http://localhost:3000
   
📖 Documentation:
   • See README.md for API endpoints
   • Check backend/utils.py for data preprocessing
   • Review ml_models/ for model implementations
    """)

if __name__ == '__main__':
    main()
