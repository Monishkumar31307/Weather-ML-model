from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json

db = SQLAlchemy()

class Location(db.Model):
    __tablename__ = 'locations'
    
    id = db.Column(db.Integer, primary_key=True)
    city = db.Column(db.String(100), nullable=False)
    country = db.Column(db.String(100), nullable=False)
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)
    timezone = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    weather_data = db.relationship('WeatherData', backref='location', lazy=True, cascade='all, delete-orphan')
    predictions = db.relationship('TemperaturePrediction', backref='location', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'id': self.id,
            'city': self.city,
            'country': self.country,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'timezone': self.timezone
        }

class WeatherData(db.Model):
    __tablename__ = 'weather_data'
    
    id = db.Column(db.Integer, primary_key=True)
    location_id = db.Column(db.Integer, db.ForeignKey('locations.id'), nullable=False)
    timestamp = db.Column(db.DateTime, nullable=False)
    
    # Temperature data
    temp_current = db.Column(db.Float, nullable=False)
    temp_min = db.Column(db.Float)
    temp_max = db.Column(db.Float)
    feels_like = db.Column(db.Float)
    
    # Weather conditions
    description = db.Column(db.String(255))
    main = db.Column(db.String(50))
    icon = db.Column(db.String(10))
    
    # Atmospheric data
    humidity = db.Column(db.Float)
    pressure = db.Column(db.Float)
    wind_speed = db.Column(db.Float)
    wind_direction = db.Column(db.Float)
    cloudiness = db.Column(db.Float)
    precipitation = db.Column(db.Float)
    visibility = db.Column(db.Float)
    
    # UV Index
    uv_index = db.Column(db.Float)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'location_id': self.location_id,
            'timestamp': self.timestamp.isoformat(),
            'temp_current': self.temp_current,
            'temp_min': self.temp_min,
            'temp_max': self.temp_max,
            'feels_like': self.feels_like,
            'description': self.description,
            'main': self.main,
            'icon': self.icon,
            'humidity': self.humidity,
            'pressure': self.pressure,
            'wind_speed': self.wind_speed,
            'wind_direction': self.wind_direction,
            'cloudiness': self.cloudiness,
            'precipitation': self.precipitation,
            'visibility': self.visibility,
            'uv_index': self.uv_index,
            'created_at': self.created_at.isoformat()
        }

class TemperaturePrediction(db.Model):
    __tablename__ = 'temperature_predictions'
    
    id = db.Column(db.Integer, primary_key=True)
    location_id = db.Column(db.Integer, db.ForeignKey('locations.id'), nullable=False)
    prediction_date = db.Column(db.DateTime, nullable=False)
    
    # Predictions from different models
    lstm_prediction = db.Column(db.Float)
    arima_prediction = db.Column(db.Float)
    rf_prediction = db.Column(db.Float)
    xgboost_prediction = db.Column(db.Float)
    ensemble_prediction = db.Column(db.Float)
    
    # Confidence intervals
    lower_bound = db.Column(db.Float)
    upper_bound = db.Column(db.Float)
    confidence = db.Column(db.Float)
    
    # Anomaly detection
    is_anomaly = db.Column(db.Boolean, default=False)
    anomaly_score = db.Column(db.Float)
    
    # Model performance
    mape = db.Column(db.Float)  # Mean Absolute Percentage Error
    rmse = db.Column(db.Float)  # Root Mean Squared Error
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'location_id': self.location_id,
            'prediction_date': self.prediction_date.isoformat(),
            'lstm_prediction': self.lstm_prediction,
            'arima_prediction': self.arima_prediction,
            'rf_prediction': self.rf_prediction,
            'xgboost_prediction': self.xgboost_prediction,
            'ensemble_prediction': self.ensemble_prediction,
            'lower_bound': self.lower_bound,
            'upper_bound': self.upper_bound,
            'confidence': self.confidence,
            'is_anomaly': self.is_anomaly,
            'anomaly_score': self.anomaly_score,
            'mape': self.mape,
            'rmse': self.rmse,
            'created_at': self.created_at.isoformat()
        }

class AnomalyAlert(db.Model):
    __tablename__ = 'anomaly_alerts'
    
    id = db.Column(db.Integer, primary_key=True)
    location_id = db.Column(db.Integer, db.ForeignKey('locations.id'), nullable=False)
    alert_type = db.Column(db.String(50), nullable=False)  # extreme_temp, unusual_pattern, etc.
    severity = db.Column(db.String(20), nullable=False)  # low, medium, high, critical
    message = db.Column(db.Text)
    anomaly_value = db.Column(db.Float)
    expected_range = db.Column(db.String(100))
    is_resolved = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    resolved_at = db.Column(db.DateTime)
    
    def to_dict(self):
        return {
            'id': self.id,
            'location_id': self.location_id,
            'alert_type': self.alert_type,
            'severity': self.severity,
            'message': self.message,
            'anomaly_value': self.anomaly_value,
            'expected_range': self.expected_range,
            'is_resolved': self.is_resolved,
            'created_at': self.created_at.isoformat(),
            'resolved_at': self.resolved_at.isoformat() if self.resolved_at else None
        }

class ModelMetrics(db.Model):
    __tablename__ = 'model_metrics'
    
    id = db.Column(db.Integer, primary_key=True)
    model_name = db.Column(db.String(100), nullable=False)
    version = db.Column(db.String(50))
    accuracy = db.Column(db.Float)
    precision = db.Column(db.Float)
    recall = db.Column(db.Float)
    f1_score = db.Column(db.Float)
    mae = db.Column(db.Float)  # Mean Absolute Error
    mse = db.Column(db.Float)  # Mean Squared Error
    rmse = db.Column(db.Float)
    training_time = db.Column(db.Float)
    last_trained = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'model_name': self.model_name,
            'version': self.version,
            'accuracy': self.accuracy,
            'precision': self.precision,
            'recall': self.recall,
            'f1_score': self.f1_score,
            'mae': self.mae,
            'mse': self.mse,
            'rmse': self.rmse,
            'training_time': self.training_time,
            'last_trained': self.last_trained.isoformat() if self.last_trained else None
        }
