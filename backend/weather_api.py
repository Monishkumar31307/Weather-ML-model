import requests
import json
from datetime import datetime
from config import Config

class WeatherAPIClient:
    """Client for fetching weather data from OpenWeatherMap API"""
    
    def __init__(self, api_key=None):
        self.api_key = api_key or Config.OPENWEATHER_API_KEY
        self.base_url = 'https://api.openweathermap.org'
        
    def get_current_weather(self, latitude, longitude):
        """Fetch current weather data"""
        try:
            url = f'{self.base_url}/data/2.5/weather'
            params = {
                'lat': latitude,
                'lon': longitude,
                'appid': self.api_key,
                'units': 'metric'
            }
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching current weather: {e}")
            return None
    
    def get_forecast(self, latitude, longitude, days=7):
        """Fetch weather forecast data"""
        try:
            url = f'{self.base_url}/data/2.5/forecast'
            params = {
                'lat': latitude,
                'lon': longitude,
                'appid': self.api_key,
                'units': 'metric',
                'cnt': days * 8  # 8 forecasts per day (3-hour intervals)
            }
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching forecast: {e}")
            return None
    
    def get_air_quality(self, latitude, longitude):
        """Fetch air quality data"""
        try:
            url = f'{self.base_url}/data/2.5/air_quality'
            params = {
                'lat': latitude,
                'lon': longitude,
                'appid': self.api_key
            }
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching air quality: {e}")
            return None
    
    def get_uv_index(self, latitude, longitude):
        """Fetch UV index data and return the value only"""
        try:
            url = f'{self.base_url}/data/2.5/uvi'
            params = {
                'lat': latitude,
                'lon': longitude,
                'appid': self.api_key
            }
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            return float(data.get('value', 0))
        except requests.exceptions.RequestException as e:
            print(f"Error fetching UV index: {e}")
            return 0.0
    
    def parse_current_weather(self, data):
        """Parse current weather API response"""
        if not data:
            return None
        
        return {
            'timestamp': datetime.fromtimestamp(data['dt']),
            'temp_current': data['main']['temp'],
            'temp_min': data['main']['temp_min'],
            'temp_max': data['main']['temp_max'],
            'feels_like': data['main']['feels_like'],
            'humidity': data['main']['humidity'],
            'pressure': data['main']['pressure'],
            'wind_speed': data['wind']['speed'],
            'wind_direction': data['wind'].get('deg', None),
            'cloudiness': data['clouds']['all'],
            'precipitation': data.get('rain', {}).get('1h', 0),
            'visibility': data.get('visibility', None),
            'main': data['weather'][0]['main'],
            'description': data['weather'][0]['description'],
            'icon': data['weather'][0]['icon']
        }
    
    def parse_forecast(self, data):
        """Parse forecast API response"""
        if not data:
            return []
        
        forecasts = []
        for item in data.get('list', []):
            forecast = {
                'timestamp': datetime.fromtimestamp(item['dt']),
                'temp_current': item['main']['temp'],
                'temp_min': item['main']['temp_min'],
                'temp_max': item['main']['temp_max'],
                'feels_like': item['main']['feels_like'],
                'humidity': item['main']['humidity'],
                'pressure': item['main']['pressure'],
                'wind_speed': item['wind']['speed'],
                'wind_direction': item['wind'].get('deg', None),
                'cloudiness': item['clouds']['all'],
                'precipitation': item.get('rain', {}).get('3h', 0),
                'visibility': item.get('visibility', None),
                'main': item['weather'][0]['main'],
                'description': item['weather'][0]['description'],
                'icon': item['weather'][0]['icon']
            }
            forecasts.append(forecast)
        
        return forecasts

class GeocodingAPI:
    """Geocoding API for converting location names to coordinates"""
    
    def __init__(self, api_key=None):
        self.api_key = api_key or Config.OPENWEATHER_API_KEY
        self.base_url = 'https://api.openweathermap.org/geo/1.0'
    
    def get_coordinates(self, city, country_code=None, limit=5):
        """Get coordinates from city name"""
        try:
            url = f'{self.base_url}/direct'
            query = city
            if country_code:
                query = f"{city},{country_code}"
            
            params = {
                'q': query,
                'limit': limit,
                'appid': self.api_key
            }
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error getting coordinates: {e}")
            return []
    
    def get_city_name(self, latitude, longitude):
        """Get city name from coordinates (reverse geocoding)"""
        try:
            url = f'{self.base_url}/reverse'
            params = {
                'lat': latitude,
                'lon': longitude,
                'limit': 1,
                'appid': self.api_key
            }
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            results = response.json()
            if results:
                return results[0]
            return None
        except requests.exceptions.RequestException as e:
            print(f"Error getting city name: {e}")
            return None
