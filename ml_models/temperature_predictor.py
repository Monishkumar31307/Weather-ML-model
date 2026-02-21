import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping
import warnings
warnings.filterwarnings('ignore')

class LSTMTemperaturePredictor:
    """LSTM-based temperature forecasting model"""
    
    def __init__(self, lookback=7, forecast_days=7):
        self.lookback = lookback
        self.forecast_days = forecast_days
        self.scaler = MinMaxScaler(feature_range=(0, 1))
        self.model = None
        self.history = None
    
    def prepare_data(self, data):
        """Prepare data for LSTM"""
        
        # Normalize data
        scaled_data = self.scaler.fit_transform(data.reshape(-1, 1))
        
        # Create sequences
        X, y = [], []
        for i in range(len(scaled_data) - self.lookback - self.forecast_days + 1):
            X.append(scaled_data[i:i + self.lookback])
            y.append(scaled_data[i + self.lookback:i + self.lookback + self.forecast_days])
        
        return np.array(X), np.array(y)
    
    def build_model(self, input_shape):
        """Build LSTM model"""
        
        self.model = Sequential([
            LSTM(50, activation='relu', input_shape=input_shape, return_sequences=True),
            Dropout(0.2),
            LSTM(50, activation='relu', return_sequences=True),
            Dropout(0.2),
            LSTM(25, activation='relu'),
            Dropout(0.2),
            Dense(self.forecast_days)
        ])
        
        self.model.compile(optimizer=Adam(learning_rate=0.001), loss='mse', metrics=['mae'])
        return self.model
    
    def train(self, X_train, y_train, epochs=100, batch_size=32, validation_split=0.2):
        """Train the model"""
        
        if not self.model:
            self.build_model((X_train.shape[1], X_train.shape[2]))
        
        early_stop = EarlyStopping(monitor='val_loss', patience=10, restore_best_weights=True)
        
        self.history = self.model.fit(
            X_train, y_train,
            epochs=epochs,
            batch_size=batch_size,
            validation_split=validation_split,
            callbacks=[early_stop],
            verbose=0
        )
        
        return self.history
    
    def predict(self, data):
        """Make predictions on new data"""
        
        if self.model is None:
            raise ValueError("Model not trained yet")
        
        scaled_data = self.scaler.transform(data.reshape(-1, 1))
        X = scaled_data[-self.lookback:].reshape(1, self.lookback, 1)
        
        predictions = self.model.predict(X, verbose=0)
        predictions_original = self.scaler.inverse_transform(predictions.reshape(-1, 1))
        
        return predictions_original.flatten()
    
    def evaluate(self, X_test, y_test):
        """Evaluate model performance"""
        
        predictions = self.model.predict(X_test, verbose=0)
        
        # Inverse transform for metrics calculation
        y_test_original = self.scaler.inverse_transform(y_test.reshape(-1, 1))
        predictions_original = self.scaler.inverse_transform(predictions.reshape(-1, 1))
        
        mse = mean_squared_error(y_test_original, predictions_original)
        mae = mean_absolute_error(y_test_original, predictions_original)
        rmse = np.sqrt(mse)
        r2 = r2_score(y_test_original, predictions_original)
        
        mape = np.mean(np.abs((y_test_original - predictions_original) / y_test_original)) * 100
        
        return {
            'mse': float(mse),
            'mae': float(mae),
            'rmse': float(rmse),
            'r2': float(r2),
            'mape': float(mape)
        }
    
    def save_model(self, path):
        """Save model to file"""
        if self.model:
            self.model.save(path)
            print(f"Model saved to {path}")
    
    def load_model(self, path):
        """Load model from file"""
        self.model = keras.models.load_model(path)
        print(f"Model loaded from {path}")

class EnsemblePredictor:
    """Ensemble model combining multiple forecasting algorithms"""
    
    def __init__(self):
        self.lstm_model = None
        self.arima_model = None
        self.rf_model = None
        self.xgb_model = None
        self.weights = {'lstm': 0.4, 'arima': 0.2, 'rf': 0.2, 'xgb': 0.2}
    
    def set_weights(self, weights):
        """Set model weights for ensemble"""
        if sum(weights.values()) != 1.0:
            # Normalize weights
            total = sum(weights.values())
            self.weights = {k: v / total for k, v in weights.items()}
        else:
            self.weights = weights
    
    def predict(self, lstm_pred, arima_pred, rf_pred, xgb_pred):
        """Make ensemble prediction"""
        
        ensemble_pred = (
            self.weights.get('lstm', 0.4) * lstm_pred +
            self.weights.get('arima', 0.2) * arima_pred +
            self.weights.get('rf', 0.2) * rf_pred +
            self.weights.get('xgb', 0.2) * xgb_pred
        )
        
        return ensemble_pred
    
    def calculate_confidence(self, predictions_list):
        """Calculate prediction confidence based on model agreement"""
        
        predictions_array = np.array(predictions_list)
        std_dev = np.std(predictions_array, axis=0)
        
        # Confidence inversely proportional to standard deviation
        confidence = 1 / (1 + std_dev)
        
        return confidence

def detect_anomalies(data, method='zscore', threshold=3):
    """Detect anomalies in temperature data"""
    
    if method == 'zscore':
        mean = np.mean(data)
        std = np.std(data)
        z_scores = np.abs((data - mean) / std)
        anomalies = z_scores > threshold
        anomaly_scores = z_scores
    
    elif method == 'iqr':
        Q1 = np.percentile(data, 25)
        Q3 = np.percentile(data, 75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        anomalies = (data < lower_bound) | (data > upper_bound)
        anomaly_scores = np.abs((data - np.median(data)) / IQR)
    
    elif method == 'isolation_forest':
        from sklearn.ensemble import IsolationForest
        iso_forest = IsolationForest(contamination=0.05, random_state=42)
        anomalies = iso_forest.fit_predict(data.reshape(-1, 1)) == -1
        anomaly_scores = -iso_forest.score_samples(data.reshape(-1, 1))
    
    else:
        raise ValueError("Unknown anomaly detection method")
    
    return anomalies, anomaly_scores

def calculate_confidence_interval(predictions, confidence=0.95):
    """Calculate confidence intervals for predictions"""
    
    from scipy import stats
    
    z_score = stats.norm.ppf(1 - (1 - confidence) / 2)
    
    mean = np.mean(predictions)
    std = np.std(predictions)
    
    margin_of_error = z_score * (std / np.sqrt(len(predictions)))
    
    lower_bound = mean - margin_of_error
    upper_bound = mean + margin_of_error
    
    return {
        'mean': float(mean),
        'lower_bound': float(lower_bound),
        'upper_bound': float(upper_bound),
        'margin_of_error': float(margin_of_error),
        'confidence_level': confidence
    }

def create_seasonal_dummy_variables(dates):
    """Create dummy variables for seasonal effects"""
    
    df = pd.DataFrame({'date': dates})
    df['month'] = pd.to_datetime(df['date']).dt.month
    df['quarter'] = pd.to_datetime(df['date']).dt.quarter
    df['season'] = df['month'].apply(
        lambda x: 'winter' if x in [12, 1, 2]
        else 'spring' if x in [3, 4, 5]
        else 'summer' if x in [6, 7, 8]
        else 'autumn'
    )
    
    # One-hot encoding
    seasonal_dummies = pd.get_dummies(df['season'], prefix='season')
    
    return seasonal_dummies.values
