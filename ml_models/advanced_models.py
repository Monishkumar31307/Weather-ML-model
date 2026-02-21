import pandas as pd
import numpy as np
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.seasonal import seasonal_decompose
from sklearn.ensemble import RandomForestRegressor
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import warnings
warnings.filterwarnings('ignore')

class ARIMAPredictor:
    """ARIMA model for temperature forecasting"""
    
    def __init__(self, order=(1, 1, 1), seasonal_order=(1, 1, 1, 7)):
        self.order = order
        self.seasonal_order = seasonal_order
        self.model = None
        self.results = None
    
    def fit(self, data):
        """Fit ARIMA model"""
        try:
            self.model = ARIMA(data, order=self.order)
            self.results = self.model.fit()
            return self.results.summary()
        except Exception as e:
            print(f"Error fitting ARIMA: {e}")
            return None
    
    def predict(self, steps=7):
        """Make predictions"""
        if self.results is None:
            raise ValueError("Model not fitted yet")
        
        forecast = self.results.get_forecast(steps=steps)
        predictions = forecast.predicted_mean.values
        
        return predictions
    
    def get_confidence_interval(self, steps=7, confidence=0.95):
        """Get confidence intervals"""
        if self.results is None:
            raise ValueError("Model not fitted yet")
        
        forecast = self.results.get_forecast(steps=steps)
        ci = forecast.conf_int(alpha=1-confidence)
        
        return {
            'predictions': forecast.predicted_mean.values,
            'lower_bound': ci.iloc[:, 0].values,
            'upper_bound': ci.iloc[:, 1].values
        }
    
    def seasonal_decompose_data(self, data, period=7):
        """Decompose time series into components"""
        if len(data) < 2 * period:
            return None
        
        decomposition = seasonal_decompose(data, model='additive', period=period)
        
        return {
            'trend': decomposition.trend.values,
            'seasonal': decomposition.seasonal.values,
            'residual': decomposition.resid.values,
            'observed': decomposition.observed.values
        }

class RandomForestWeatherPredictor:
    """Random Forest model for temperature prediction"""
    
    def __init__(self, n_estimators=100, max_depth=20, random_state=42):
        self.n_estimators = n_estimators
        self.max_depth = max_depth
        self.random_state = random_state
        self.model = RandomForestRegressor(
            n_estimators=n_estimators,
            max_depth=max_depth,
            random_state=random_state,
            n_jobs=-1
        )
        self.feature_importance = None
    
    def prepare_features(self, data, lookback=7):
        """Prepare features from time series data"""
        
        X, y = [], []
        
        for i in range(len(data) - lookback):
            # Temporal features
            lookback_temps = data[i:i+lookback]
            
            features = [
                np.mean(lookback_temps),      # Average temperature
                np.max(lookback_temps),        # Max temperature
                np.min(lookback_temps),        # Min temperature
                np.std(lookback_temps),        # Standard deviation
                lookback_temps[-1],            # Last temperature (trend)
                lookback_temps[-1] - lookback_temps[-2] if i > 0 else 0,  # Rate of change
            ]
            
            X.append(features)
            y.append(data[i + lookback])
        
        return np.array(X), np.array(y)
    
    def train(self, X_train, y_train):
        """Train the model"""
        self.model.fit(X_train, y_train)
        self.feature_importance = self.model.feature_importances_
        return self.model
    
    def predict(self, X):
        """Make predictions"""
        return self.model.predict(X)
    
    def evaluate(self, X_test, y_test):
        """Evaluate model"""
        predictions = self.predict(X_test)
        
        mse = mean_squared_error(y_test, predictions)
        mae = mean_absolute_error(y_test, predictions)
        rmse = np.sqrt(mse)
        r2 = r2_score(y_test, predictions)
        mape = np.mean(np.abs((y_test - predictions) / y_test)) * 100
        
        return {
            'mse': float(mse),
            'mae': float(mae),
            'rmse': float(rmse),
            'r2': float(r2),
            'mape': float(mape)
        }

class XGBoostWeatherPredictor:
    """XGBoost model for temperature prediction"""
    
    def __init__(self, max_depth=7, learning_rate=0.1, n_estimators=100):
        self.max_depth = max_depth
        self.learning_rate = learning_rate
        self.n_estimators = n_estimators
        self.model = xgb.XGBRegressor(
            max_depth=max_depth,
            learning_rate=learning_rate,
            n_estimators=n_estimators,
            random_state=42,
            subsample=0.8,
            colsample_bytree=0.8
        )
        self.feature_importance = None
    
    def prepare_features(self, data, lookback=7):
        """Prepare features from time series data"""
        
        X, y = [], []
        
        for i in range(len(data) - lookback):
            lookback_temps = data[i:i+lookback]
            
            features = [
                np.mean(lookback_temps),      # Average temperature
                np.max(lookback_temps),        # Max temperature
                np.min(lookback_temps),        # Min temperature
                np.std(lookback_temps),        # Standard deviation
                np.median(lookback_temps),     # Median temperature
                lookback_temps[-1],            # Last temperature
                lookback_temps[-1] - np.mean(lookback_temps),  # Deviation from mean
            ]
            
            X.append(features)
            y.append(data[i + lookback])
        
        return np.array(X), np.array(y)
    
    def train(self, X_train, y_train, eval_set=None):
        """Train the model"""
        self.model.fit(
            X_train, y_train,
            eval_set=eval_set,
            early_stopping_rounds=10,
            verbose=False
        )
        self.feature_importance = self.model.feature_importances_
        return self.model
    
    def predict(self, X):
        """Make predictions"""
        return self.model.predict(X)
    
    def evaluate(self, X_test, y_test):
        """Evaluate model"""
        predictions = self.predict(X_test)
        
        mse = mean_squared_error(y_test, predictions)
        mae = mean_absolute_error(y_test, predictions)
        rmse = np.sqrt(mse)
        r2 = r2_score(y_test, predictions)
        mape = np.mean(np.abs((y_test - predictions) / y_test)) * 100
        
        return {
            'mse': float(mse),
            'mae': float(mae),
            'rmse': float(rmse),
            'r2': float(r2),
            'mape': float(mape)
        }

class MultiModelEnsemble:
    """Ensemble combining all individual models"""
    
    def __init__(self):
        self.lstm_predictor = None
        self.arima_predictor = None
        self.rf_predictor = None
        self.xgb_predictor = None
        self.weights = {'lstm': 0.35, 'arima': 0.25, 'rf': 0.2, 'xgb': 0.2}
    
    def train_all_models(self, data, lookback=7):
        """Train all models on the same data"""
        
        try:
            # ARIMA
            self.arima_predictor = ARIMAPredictor()
            self.arima_predictor.fit(data)
            
            # Random Forest
            self.rf_predictor = RandomForestWeatherPredictor()
            X_rf, y_rf = self.rf_predictor.prepare_features(data, lookback)
            if len(X_rf) > 0:
                self.rf_predictor.train(X_rf, y_rf)
            
            # XGBoost
            self.xgb_predictor = XGBoostWeatherPredictor()
            X_xgb, y_xgb = self.xgb_predictor.prepare_features(data, lookback)
            if len(X_xgb) > 0:
                self.xgb_predictor.train(X_xgb, y_xgb)
            
            return True
        
        except Exception as e:
            print(f"Error training models: {e}")
            return False
    
    def predict_ensemble(self, lstm_pred, steps=7):
        """Make ensemble predictions"""
        
        predictions = {
            'lstm': lstm_pred,
            'arima': None,
            'rf': None,
            'xgb': None,
            'ensemble': None
        }
        
        try:
            if self.arima_predictor:
                predictions['arima'] = self.arima_predictor.predict(steps)
        except:
            pass
        
        # Calculate ensemble prediction
        pred_list = [p for p in predictions.values() if p is not None and p is not None]
        
        if len(pred_list) > 1:
            ensemble_pred = np.mean(pred_list, axis=0)
        else:
            ensemble_pred = lstm_pred
        
        predictions['ensemble'] = ensemble_pred
        
        return predictions
    
    def set_weights(self, weights):
        """Set weights for ensemble"""
        total = sum(weights.values())
        if total > 0:
            self.weights = {k: v/total for k, v in weights.items()}
    
    def get_weighted_prediction(self, predictions_dict):
        """Get weighted ensemble prediction"""
        
        weighted_pred = np.zeros_like(predictions_dict.get('ensemble', predictions_dict['lstm']))
        
        for model, weight in self.weights.items():
            if model in predictions_dict and predictions_dict[model] is not None:
                pred_array = np.array(predictions_dict[model])
                if len(pred_array) > 0:
                    weighted_pred += weight * pred_array
        
        return weighted_pred
