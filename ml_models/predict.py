"""
Prediction Module
Generate temperature predictions using trained ML models
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import sys
sys.path.append('../backend')

from ml_models.temperature_predictor import LSTMTemperaturePredictor, detect_anomalies
from ml_models.advanced_models import ARIMAPredictor, MultiModelEnsemble
from backend.models import db, TemperaturePrediction, Location
from backend.app import create_app
import warnings
warnings.filterwarnings('ignore')

class TemperaturePredictor:
    """Generate temperature predictions"""
    
    def __init__(self):
        self.app = create_app()
        self.lstm_model = None
        self.arima_model = None
        self.ensemble = MultiModelEnsemble()
    
    def generate_predictions_for_location(self, location_id, days=7):
        """Generate predictions for a specific location"""
        
        with self.app.app_context():
            try:
                location = Location.query.get(location_id)
                if not location:
                    print(f"Location not found: {location_id}")
                    return False
                
                # Get recent historical data
                from backend.models import WeatherData
                recent_data = WeatherData.query.filter_by(
                    location_id=location_id
                ).order_by(WeatherData.timestamp.desc()).limit(60).all()
                
                if not recent_data:
                    print(f"No historical data for location: {location.city}")
                    return False
                
                # Prepare data
                temperatures = np.array([w.temp_current for w in reversed(recent_data)])
                
                # LSTM Prediction
                lstm_pred = self._lstm_predict(temperatures, days)
                
                # ARIMA Prediction
                arima_pred = self._arima_predict(temperatures, days)
                
                # Ensemble Prediction
                ensemble_pred = self._ensemble_predict(lstm_pred, arima_pred, days)
                
                # Anomaly Detection
                anomaly_scores = self._detect_anomalies(ensemble_pred)
                
                # Store predictions
                for i in range(days):
                    pred_date = datetime.utcnow() + timedelta(days=i+1)
                    
                    prediction = TemperaturePrediction(
                        location_id=location_id,
                        prediction_date=pred_date,
                        lstm_prediction=float(lstm_pred[i]) if lstm_pred is not None else None,
                        arima_prediction=float(arima_pred[i]) if arima_pred is not None else None,
                        ensemble_prediction=float(ensemble_pred[i]),
                        is_anomaly=bool(anomaly_scores[i] > 0.7),
                        anomaly_score=float(anomaly_scores[i])
                    )
                    
                    db.session.add(prediction)
                
                db.session.commit()
                print(f"✓ Generated {days}-day predictions for {location.city}")
                return True
            
            except Exception as e:
                print(f"Error generating predictions: {e}")
                db.session.rollback()
                return False
    
    def _lstm_predict(self, temperatures, days):
        """Generate LSTM predictions"""
        try:
            lstm = LSTMTemperaturePredictor(lookback=7, forecast_days=days)
            X, y = lstm.prepare_data(temperatures)
            if len(X) > 0:
                lstm.build_model((X.shape[1], X.shape[2]))
                lstm.train(X, y, epochs=20, verbose=0)
                predictions = lstm.predict(temperatures[-7:])
                return predictions
        except:
            pass
        return None
    
    def _arima_predict(self, temperatures, days):
        """Generate ARIMA predictions"""
        try:
            arima = ARIMAPredictor(order=(1, 1, 1))
            arima.fit(temperatures)
            predictions = arima.predict(steps=days)
            return predictions
        except:
            pass
        return None
    
    def _ensemble_predict(self, lstm_pred, arima_pred, days):
        """Generate ensemble predictions"""
        predictions = np.zeros(days)
        weights = {'lstm': 0.6, 'arima': 0.4}
        
        weight_sum = 0
        
        if lstm_pred is not None:
            predictions += weights['lstm'] * lstm_pred
            weight_sum += weights['lstm']
        
        if arima_pred is not None:
            predictions += weights['arima'] * arima_pred
            weight_sum += weights['arima']
        
        if weight_sum > 0:
            predictions = predictions / weight_sum
        
        return predictions
    
    def _detect_anomalies(self, predictions):
        """Detect anomalies in predictions"""
        mean = np.mean(predictions)
        std = np.std(predictions)
        
        # Z-score based anomaly detection
        z_scores = np.abs((predictions - mean) / std)
        anomaly_scores = 1 / (1 + np.exp(-z_scores))  # Sigmoid to [0, 1]
        
        return anomaly_scores

def main():
    """Main prediction generation"""
    
    print("\n" + "🌍" * 15)
    print("Temperature Prediction Generation")
    print("🌍" * 15 + "\n")
    
    predictor = TemperaturePredictor()
    
    with predictor.app.app_context():
        from backend.models import Location
        
        # Get all locations
        locations = Location.query.all()
        
        if not locations:
            print("No locations found in database.")
            print("Run: python ml_models/data_collector.py")
            return
        
        print(f"📍 Generating predictions for {len(locations)} locations...\n")
        
        success = 0
        failed = 0
        
        for location in locations:
            if predictor.generate_predictions_for_location(location.id, days=7):
                success += 1
            else:
                failed += 1
        
        print(f"\n✅ Prediction Generation Complete")
        print(f"   Successful: {success}")
        print(f"   Failed: {failed}")
        
        # Show sample predictions
        print("\n📊 Sample Predictions:")
        from backend.models import TemperaturePrediction
        
        sample_preds = TemperaturePrediction.query.limit(5).all()
        for pred in sample_preds:
            print(f"   {pred.location.city}: {pred.ensemble_prediction:.1f}°C on {pred.prediction_date.date()}")

if __name__ == '__main__':
    main()
