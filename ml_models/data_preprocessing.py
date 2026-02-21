import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)

class DataPreprocessor:
    """Preprocessing pipeline for weather data"""
    
    def __init__(self):
        self.scaler = StandardScaler()
    
    def handle_missing_values(self, data, method='interpolate'):
        """Handle missing values in weather data"""
        
        if method == 'interpolate':
            data = data.interpolate(method='linear', limit_direction='both')
        elif method == 'forward_fill':
            data = data.fillna(method='ffill').fillna(method='bfill')
        elif method == 'mean':
            data = data.fillna(data.mean())
        
        return data
    
    def remove_outliers(self, data, method='iqr', threshold=1.5):
        """Remove or cap outliers in data"""
        
        if method == 'iqr':
            Q1 = data.quantile(0.25)
            Q3 = data.quantile(0.75)
            IQR = Q3 - Q1
            
            lower_bound = Q1 - threshold * IQR
            upper_bound = Q3 + threshold * IQR
            
            # Cap outliers instead of removing
            data = np.clip(data, lower_bound, upper_bound)
        
        elif method == 'zscore':
            from scipy import stats
            z_scores = np.abs(stats.zscore(data))
            data = data[z_scores < threshold]
        
        return data
    
    def normalize_features(self, data, method='standard'):
        """Normalize features"""
        
        if method == 'standard':
            # Z-score normalization
            return (data - data.mean()) / data.std()
        
        elif method == 'minmax':
            # Min-Max normalization
            return (data - data.min()) / (data.max() - data.min())
        
        return data
    
    def create_lag_features(self, data, lags=[1, 7, 14, 30]):
        """Create lagged features for time series"""
        
        lagged_features = {}
        for lag in lags:
            lagged_features[f'lag_{lag}'] = data.shift(lag)
        
        return pd.DataFrame(lagged_features)
    
    def create_rolling_statistics(self, data, windows=[7, 14, 30]):
        """Create rolling statistics features"""
        
        rolling_stats = {}
        for window in windows:
            rolling_stats[f'rolling_mean_{window}'] = data.rolling(window).mean()
            rolling_stats[f'rolling_std_{window}'] = data.rolling(window).std()
            rolling_stats[f'rolling_min_{window}'] = data.rolling(window).min()
            rolling_stats[f'rolling_max_{window}'] = data.rolling(window).max()
        
        return pd.DataFrame(rolling_stats)
    
    def create_temporal_features(self, timestamps):
        """Create temporal features from timestamps"""
        
        temporal_features = {
            'day_of_week': pd.to_datetime(timestamps).dt.dayofweek,
            'day_of_month': pd.to_datetime(timestamps).dt.day,
            'month': pd.to_datetime(timestamps).dt.month,
            'quarter': pd.to_datetime(timestamps).dt.quarter,
            'is_weekend': pd.to_datetime(timestamps).dt.dayofweek.isin([5, 6]).astype(int),
            'day_of_year': pd.to_datetime(timestamps).dt.dayofyear,
        }
        
        # Add sine/cosine encoding for cyclical features
        temporal_features['month_sin'] = np.sin(2 * np.pi * temporal_features['month'] / 12)
        temporal_features['month_cos'] = np.cos(2 * np.pi * temporal_features['month'] / 12)
        temporal_features['day_of_year_sin'] = np.sin(2 * np.pi * temporal_features['day_of_year'] / 365)
        temporal_features['day_of_year_cos'] = np.cos(2 * np.pi * temporal_features['day_of_year'] / 365)
        
        return pd.DataFrame(temporal_features)
    
    def preprocess_pipeline(self, data, temperature_column='temp_current'):
        """Complete preprocessing pipeline"""
        
        df = data.copy()
        logger.info("Starting data preprocessing...")
        
        # Handle missing values
        logger.info("Handling missing values...")
        df[temperature_column] = self.handle_missing_values(df[temperature_column])
        
        # Remove outliers
        logger.info("Removing outliers...")
        df[temperature_column] = self.remove_outliers(df[temperature_column])
        
        # Create features
        logger.info("Creating features...")
        
        # Temporal features
        temporal = self.create_temporal_features(df['timestamp'])
        
        # Lag features
        lag = self.create_lag_features(df[temperature_column])
        
        # Rolling statistics
        rolling = self.create_rolling_statistics(df[temperature_column])
        
        # Combine all features
        df_processed = pd.concat([
            df[[temperature_column]],
            temporal,
            lag,
            rolling
        ], axis=1)
        
        # Drop rows with NaN (from lag and rolling features)
        df_processed = df_processed.dropna()
        
        logger.info(f"Preprocessing complete. {len(df_processed)} rows remaining.")
        
        return df_processed
    
    def split_train_test(self, data, test_size=0.2, shuffle=False):
        """Split data into train and test sets"""
        
        split_idx = int(len(data) * (1 - test_size))
        
        if shuffle:
            data = data.sample(frac=1, random_state=42)
        
        train = data.iloc[:split_idx]
        test = data.iloc[split_idx:]
        
        return train, test

def create_training_dataset(weather_data_list):
    """Create a complete training dataset from weather data"""
    
    df = pd.DataFrame(weather_data_list)
    
    if 'timestamp' in df.columns:
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df = df.sort_values('timestamp')
    
    preprocessor = DataPreprocessor()
    processed = preprocessor.preprocess_pipeline(df)
    
    return processed

def export_processed_data(data, filename='processed_weather_data.csv'):
    """Export processed data to CSV"""
    
    data.to_csv(filename, index=False)
    logger.info(f"Data exported to {filename}")
    return filename
