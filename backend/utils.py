import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json

def prepare_time_series_data(weather_data, lookback_period=7):
    """Prepare data for time series analysis"""
    
    # Convert to dataframe if not already
    if isinstance(weather_data, list):
        df = pd.DataFrame(weather_data)
    else:
        df = weather_data.copy()
    
    # Sort by timestamp
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df = df.sort_values('timestamp')
    
    # Extract date features
    df['hour'] = df['timestamp'].dt.hour
    df['day_of_week'] = df['timestamp'].dt.dayofweek
    df['month'] = df['timestamp'].dt.month
    df['day'] = df['timestamp'].dt.day
    
    return df

def calculate_moving_average(data, window=7):
    """Calculate moving average"""
    return data.rolling(window=window, min_periods=1).mean()

def calculate_exponential_moving_average(data, span=7):
    """Calculate exponential moving average"""
    return data.ewm(span=span, adjust=False).mean()

def detect_outliers(data, threshold=3):
    """Detect outliers using Z-score"""
    mean = np.mean(data)
    std = np.std(data)
    z_scores = np.abs((data - mean) / std)
    return z_scores > threshold

def normalize_data(data, feature_range=(0, 1)):
    """Normalize data to specified range"""
    min_val = np.min(data)
    max_val = np.max(data)
    normalized = (data - min_val) / (max_val - min_val)
    range_min, range_max = feature_range
    return normalized * (range_max - range_min) + range_min

def denormalize_data(normalized_data, original_min, original_max, feature_range=(0, 1)):
    """Reverse normalization"""
    range_min, range_max = feature_range
    original = (normalized_data - range_min) / (range_max - range_min)
    return original * (original_max - original_min) + original_min

def calculate_metrics(actual, predicted):
    """Calculate prediction metrics"""
    
    mae = np.mean(np.abs(actual - predicted))
    mse = np.mean((actual - predicted) ** 2)
    rmse = np.sqrt(mse)
    
    # Mean Absolute Percentage Error
    mask = actual != 0
    mape = np.mean(np.abs((actual[mask] - predicted[mask]) / actual[mask])) * 100
    
    # R-squared
    ss_res = np.sum((actual - predicted) ** 2)
    ss_tot = np.sum((actual - np.mean(actual)) ** 2)
    r2 = 1 - (ss_res / ss_tot) if ss_tot != 0 else 0
    
    return {
        'mae': float(mae),
        'mse': float(mse),
        'rmse': float(rmse),
        'mape': float(mape),
        'r2': float(r2)
    }

def get_date_range(start_date, end_date):
    """Get list of dates between start and end"""
    dates = []
    current = start_date
    while current <= end_date:
        dates.append(current)
        current += timedelta(days=1)
    return dates

def aggregate_hourly_to_daily(hourly_data):
    """Aggregate hourly weather data to daily"""
    
    df = pd.DataFrame(hourly_data)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df['date'] = df['timestamp'].dt.date
    
    daily = df.groupby('date').agg({
        'temp_current': 'mean',
        'temp_min': 'min',
        'temp_max': 'max',
        'humidity': 'mean',
        'pressure': 'mean',
        'wind_speed': 'mean',
        'precipitation': 'sum',
        'cloudiness': 'mean'
    }).reset_index()
    
    return daily

def create_lagged_features(data, lag=7):
    """Create lagged features for time series"""
    
    lagged = pd.DataFrame()
    for i in range(1, lag + 1):
        lagged[f'lag_{i}'] = data.shift(i)
    
    return lagged

def format_temperature_response(data):
    """Format temperature data for API response"""
    
    if isinstance(data, dict):
        return {
            'temperature': round(data.get('temp_current', 0), 1),
            'feels_like': round(data.get('feels_like', 0), 1),
            'humidity': round(data.get('humidity', 0), 1),
            'pressure': round(data.get('pressure', 0), 1),
            'description': data.get('description', ''),
            'icon': data.get('icon', ''),
            'timestamp': data.get('timestamp')
        }
    return data

def calculate_season(month):
    """Calculate season from month"""
    if month in [12, 1, 2]:
        return 'winter'
    elif month in [3, 4, 5]:
        return 'spring'
    elif month in [6, 7, 8]:
        return 'summer'
    else:
        return 'autumn'

def get_weather_description(main, description):
    """Get detailed weather description"""
    descriptions = {
        'Clear': '☀️ Clear sky',
        'Clouds': '☁️ Cloudy',
        'Rain': '🌧️ Rainy',
        'Drizzle': '🌦️ Drizzle',
        'Thunderstorm': '⛈️ Thunderstorm',
        'Snow': '❄️ Snowy',
        'Mist': '🌫️ Misty',
        'Smoke': '💨 Smoky',
        'Haze': '🌫️ Hazy',
        'Dust': '🌪️ Dusty',
        'Fog': '🌫️ Foggy',
        'Sand': '🌪️ Sandy',
        'Ash': '💨 Ashy',
        'Squall': '💨 Squall',
        'Tornado': '🌪️ Tornado'
    }
    return descriptions.get(main, description)

def create_temperature_alert(current_temp, prev_avg, location, threshold=5):
    """Create alert if temperature changes dramatically"""
    
    alert = None
    if abs(current_temp - prev_avg) > threshold:
        change = current_temp - prev_avg
        alert = {
            'type': 'temperature_change',
            'severity': 'high' if abs(change) > 10 else 'medium',
            'message': f'Temperature has changed by {abs(change):.1f}°C in {location}',
            'value': current_temp,
            'expected_range': f'{prev_avg - threshold}°C to {prev_avg + threshold}°C'
        }
    
    return alert
