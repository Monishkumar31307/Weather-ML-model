"""
Data Collection Module
Handles real-time weather data fetching and storage
"""

import sys
sys.path.append('../backend')

from datetime import datetime, timedelta
import pandas as pd
import numpy as np
import logging

from backend.weather_api import WeatherAPIClient, GeocodingAPI
from backend.models import db, Location, WeatherData
from backend.app import create_app

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('data_collection.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class DataCollector:
    """Collect and store weather data"""
    
    def __init__(self):
        self.weather_api = WeatherAPIClient()
        self.geocoding_api = GeocodingAPI()
        self.app = create_app()
    
    def collect_weather_for_location(self, city, country):
        """Collect current weather for a location"""
        
        with self.app.app_context():
            try:
                # Get or create location
                location = Location.query.filter_by(
                    city=city, country=country
                ).first()
                
                if not location:
                    results = self.geocoding_api.get_coordinates(city, country)
                    if not results:
                        logger.warning(f"Could not find coordinates for {city}, {country}")
                        return False
                    
                    result = results[0]
                    location = Location(
                        city=result.get('name', city),
                        country=result.get('country', country),
                        latitude=result.get('lat'),
                        longitude=result.get('lon')
                    )
                    db.session.add(location)
                    db.session.commit()
                
                # Fetch current weather
                weather_data = self.weather_api.get_current_weather(
                    location.latitude,
                    location.longitude
                )
                
                if not weather_data:
                    logger.warning(f"Failed to fetch weather for {city}")
                    return False
                
                parsed_data = self.weather_api.parse_current_weather(weather_data)
                
                # Store in database
                weather_entry = WeatherData(
                    location_id=location.id,
                    **parsed_data
                )
                
                db.session.add(weather_entry)
                db.session.commit()
                
                logger.info(f"✓ Data collected for {city}: {parsed_data['temp_current']}°C")
                return True
            
            except Exception as e:
                logger.error(f"Error collecting weather for {city}: {e}")
                db.session.rollback()
                return False
    
    def collect_forecast_for_location(self, city, country, days=7):
        """Collect weather forecast for a location"""
        
        with self.app.app_context():
            try:
                location = Location.query.filter_by(
                    city=city, country=country
                ).first()
                
                if not location:
                    logger.warning(f"Location not found: {city}, {country}")
                    return False
                
                forecast_data = self.weather_api.get_forecast(
                    location.latitude,
                    location.longitude,
                    days
                )
                
                if not forecast_data:
                    logger.warning(f"Failed to fetch forecast for {city}")
                    return False
                
                parsed_forecasts = self.weather_api.parse_forecast(forecast_data)
                
                # Store forecasts
                for forecast in parsed_forecasts:
                    weather_entry = WeatherData(
                        location_id=location.id,
                        **forecast
                    )
                    db.session.add(weather_entry)
                
                db.session.commit()
                logger.info(f"✓ Forecast collected for {city} ({len(parsed_forecasts)} entries)")
                return True
            
            except Exception as e:
                logger.error(f"Error collecting forecast for {city}: {e}")
                db.session.rollback()
                return False
    
    def collect_for_multiple_locations(self, locations, include_forecast=False):
        """Collect data for multiple locations"""
        
        success_count = 0
        fail_count = 0
        
        for city, country in locations:
            if self.collect_weather_for_location(city, country):
                success_count += 1
            else:
                fail_count += 1
            
            if include_forecast:
                self.collect_forecast_for_location(city, country)
        
        logger.info(f"Collection summary: {success_count} success, {fail_count} failed")
        return success_count, fail_count

def main():
    """Main data collection routine"""
    
    print("\n" + "🌍" * 15)
    print("Weather Data Collection")
    print("🌍" * 15 + "\n")
    
    collector = DataCollector()
    
    # List of major cities to monitor
    locations = [
        ('New York', 'US'),
        ('London', 'GB'),
        ('Tokyo', 'JP'),
        ('Sydney', 'AU'),
        ('Dubai', 'AE'),
        ('Singapore', 'SG'),
        ('Mumbai', 'IN'),
        ('São Paulo', 'BR'),
        ('Mexico City', 'MX'),
        ('Moscow', 'RU'),
    ]
    
    print(f"📊 Collecting data for {len(locations)} major cities...\n")
    
    # Collect current weather and forecast
    success, failed = collector.collect_for_multiple_locations(
        locations,
        include_forecast=True
    )
    
    print(f"\n✅ Data Collection Complete")
    print(f"   Successful: {success}")
    print(f"   Failed: {failed}")
    
    print("\n💾 Data Storage Summary:")
    print("   Location: SQLite database (weather_data.db)")
    print("   Tables: locations, weather_data, predictions, anomalies")
    
    print("\n📈 Next Steps:")
    print("   1. Run training pipeline: python ml_models/training_pipeline.py")
    print("   2. Generate predictions: python ml_models/predict.py")
    print("   3. Start backend: python backend/app.py")
    print("   4. Start frontend: npm start (in frontend/)")

if __name__ == '__main__':
    main()
