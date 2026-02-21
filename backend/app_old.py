from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
import os
from datetime import datetime, timedelta

from config import config
from models import db, Location, WeatherData, TemperaturePrediction, AnomalyAlert, ModelMetrics
from weather_api import WeatherAPIClient, GeocodingAPI
from utils import (
    prepare_time_series_data, calculate_moving_average, detect_outliers,
    format_temperature_response, calculate_season, get_weather_description,
    create_temperature_alert, calculate_metrics
)

# Load environment variables
load_dotenv()

# Initialize Flask app
def create_app(config_name='development'):
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    db.init_app(app)
    CORS(app, resources={r"/api/*": {"origins": "*"}})
    
    # Initialize APIs
    weather_api = WeatherAPIClient()
    geocoding_api = GeocodingAPI()
    
    with app.app_context():
        db.create_all()
    
    # ==================== Helper Functions ====================
    
    def get_or_create_location(city, country):
        """Get existing location or create new one"""
        location = Location.query.filter_by(city=city, country=country).first()
        if location:
            return location
        
        # Get coordinates from geocoding API
        results = geocoding_api.get_coordinates(city, country)
        if not results:
            return None
        
        result = results[0]
        location = Location(
            city=result.get('name', city),
            country=result.get('country', country),
            latitude=result.get('lat'),
            longitude=result.get('lon'),
            timezone=result.get('timezone', 'UTC')
        )
        db.session.add(location)
        db.session.commit()
        return location
    
    # ==================== Routes ====================
    
    @app.route('/api/health', methods=['GET'])
    def health_check():
        """Health check endpoint"""
        return jsonify({
            'status': 'healthy',
            'timestamp': datetime.utcnow().isoformat(),
            'message': 'Global Temperature Intelligence System is running'
        }), 200
    
    @app.route('/api/weather/current/<city>/<country>', methods=['GET'])
    def get_current_weather(city, country):
        """Get current weather for a location"""
        try:
            location = get_or_create_location(city, country)
            if not location:
                return jsonify({'error': 'Location not found'}), 404
            
            # Fetch current weather
            weather_data = weather_api.get_current_weather(location.latitude, location.longitude)
            parsed_data = weather_api.parse_current_weather(weather_data)
            
            if not parsed_data:
                return jsonify({'error': 'Failed to fetch weather data'}), 500
            
            # Save to database
            weather_entry = WeatherData(
                location_id=location.id,
                **parsed_data
            )
            weather_entry.uv_index = weather_api.get_uv_index(location.latitude, location.longitude) or 0
            db.session.add(weather_entry)
            db.session.commit()
            
            # Format response
            response_data = {
                'location': location.to_dict(),
                'current': format_temperature_response(parsed_data),
                'season': calculate_season(parsed_data['timestamp'].month),
                'unix_timestamp': int(parsed_data['timestamp'].timestamp())
            }
            
            return jsonify(response_data), 200
        
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/weather/forecast/<city>/<country>', methods=['GET'])
    def get_forecast(city, country):
        """Get weather forecast for a location"""
        try:
            days = request.args.get('days', 7, type=int)
            
            location = get_or_create_location(city, country)
            if not location:
                return jsonify({'error': 'Location not found'}), 404
            
            # Fetch forecast
            forecast_data = weather_api.get_forecast(location.latitude, location.longitude, days)
            parsed_forecasts = weather_api.parse_forecast(forecast_data)
            
            if not parsed_forecasts:
                return jsonify({'error': 'Failed to fetch forecast data'}), 500
            
            # Save to database
            for forecast in parsed_forecasts:
                weather_entry = WeatherData(
                    location_id=location.id,
                    **forecast
                )
                db.session.add(weather_entry)
            db.session.commit()
            
            # Format response
            formatted_forecasts = []
            for forecast in parsed_forecasts:
                formatted_forecasts.append({
                    'timestamp': forecast['timestamp'].isoformat(),
                    'temperature': round(forecast['temp_current'], 1),
                    'temp_min': round(forecast['temp_min'], 1),
                    'temp_max': round(forecast['temp_max'], 1),
                    'humidity': round(forecast['humidity'], 1),
                    'wind_speed': round(forecast['wind_speed'], 1),
                    'description': forecast['description'],
                    'icon': forecast['icon'],
                    'precipitation': round(forecast['precipitation'], 1)
                })
            
            response_data = {
                'location': location.to_dict(),
                'forecast': formatted_forecasts,
                'days_ahead': days,
                'timezone': location.timezone
            }
            
            return jsonify(response_data), 200
        
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/weather/historical/<int:location_id>', methods=['GET'])
    def get_historical_data(location_id):
        """Get historical weather data"""
        try:
            days = request.args.get('days', 30, type=int)
            
            location = Location.query.get(location_id)
            if not location:
                return jsonify({'error': 'Location not found'}), 404
            
            # Query historical data
            start_date = datetime.utcnow() - timedelta(days=days)
            historical = WeatherData.query.filter(
                WeatherData.location_id == location_id,
                WeatherData.timestamp >= start_date
            ).order_by(WeatherData.timestamp).all()
            
            data = [entry.to_dict() for entry in historical]
            
            return jsonify({
                'location': location.to_dict(),
                'historical_data': data,
                'days_back': days
            }), 200
        
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/predictions/<city>/<country>', methods=['GET'])
    def get_predictions(city, country):
        """Get temperature predictions for a location"""
        try:
            days = request.args.get('days', 7, type=int)
            
            location = get_or_create_location(city, country)
            if not location:
                return jsonify({'error': 'Location not found'}), 404
            
            # Get predictions from database
            predictions = TemperaturePrediction.query.filter(
                TemperaturePrediction.location_id == location.id,
                TemperaturePrediction.prediction_date >= datetime.utcnow()
            ).order_by(TemperaturePrediction.prediction_date).limit(days).all()
            
            prediction_data = [pred.to_dict() for pred in predictions]
            
            return jsonify({
                'location': location.to_dict(),
                'predictions': prediction_data,
                'days_ahead': days,
                'model_ensemble': True,
                'confidence_level': 0.85
            }), 200
        
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/anomalies/<int:location_id>', methods=['GET'])
    def get_anomalies(location_id):
        """Get anomaly alerts for a location"""
        try:
            days = request.args.get('days', 30, type=int)
            
            location = Location.query.get(location_id)
            if not location:
                return jsonify({'error': 'Location not found'}), 404
            
            start_date = datetime.utcnow() - timedelta(days=days)
            anomalies = AnomalyAlert.query.filter(
                AnomalyAlert.location_id == location_id,
                AnomalyAlert.created_at >= start_date
            ).order_by(AnomalyAlert.created_at.desc()).all()
            
            anomaly_data = [alert.to_dict() for alert in anomalies]
            
            return jsonify({
                'location': location.to_dict(),
                'anomalies': anomaly_data,
                'total_anomalies': len(anomaly_data)
            }), 200
        
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/locations', methods=['GET'])
    def get_locations():
        """Get all monitored locations"""
        try:
            locations = Location.query.all()
            location_data = [loc.to_dict() for loc in locations]
            
            return jsonify({
                'locations': location_data,
                'total': len(location_data)
            }), 200
        
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/locations', methods=['POST'])
    def add_location():
        """Add a new location to monitor"""
        try:
            data = request.get_json()
            city = data.get('city')
            country = data.get('country')
            
            if not city or not country:
                return jsonify({'error': 'City and country are required'}), 400
            
            location = get_or_create_location(city, country)
            if not location:
                return jsonify({'error': 'Could not find location coordinates'}), 400
            
            return jsonify({
                'message': 'Location added successfully',
                'location': location.to_dict()
            }), 201
        
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/model-metrics', methods=['GET'])
    def get_model_metrics():
        """Get model performance metrics"""
        try:
            metrics = ModelMetrics.query.all()
            metrics_data = [m.to_dict() for m in metrics]
            
            return jsonify({
                'metrics': metrics_data,
                'total_models': len(metrics_data)
            }), 200
        
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/statistics/<int:location_id>', methods=['GET'])
    def get_statistics(location_id):
        """Get weather statistics for a location"""
        try:
            days = request.args.get('days', 30, type=int)
            
            location = Location.query.get(location_id)
            if not location:
                return jsonify({'error': 'Location not found'}), 404
            
            start_date = datetime.utcnow() - timedelta(days=days)
            weather_data = WeatherData.query.filter(
                WeatherData.location_id == location_id,
                WeatherData.timestamp >= start_date
            ).all()
            
            if not weather_data:
                return jsonify({'error': 'No data available'}), 404
            
            temperatures = [w.temp_current for w in weather_data if w.temp_current]
            humidities = [w.humidity for w in weather_data if w.humidity]
            wind_speeds = [w.wind_speed for w in weather_data if w.wind_speed]
            
            stats = {
                'temperature': {
                    'avg': round(sum(temperatures) / len(temperatures), 2) if temperatures else 0,
                    'max': round(max(temperatures), 2) if temperatures else 0,
                    'min': round(min(temperatures), 2) if temperatures else 0,
                    'std_dev': round(np.std(temperatures), 2) if temperatures else 0
                },
                'humidity': {
                    'avg': round(sum(humidities) / len(humidities), 2) if humidities else 0,
                    'max': round(max(humidities), 2) if humidities else 0,
                    'min': round(min(humidities), 2) if humidities else 0
                },
                'wind': {
                    'avg': round(sum(wind_speeds) / len(wind_speeds), 2) if wind_speeds else 0,
                    'max': round(max(wind_speeds), 2) if wind_speeds else 0,
                    'min': round(min(wind_speeds), 2) if wind_speeds else 0
                },
                'data_points': len(weather_data),
                'days': days
            }
            
            return jsonify({
                'location': location.to_dict(),
                'statistics': stats
            }), 200
        
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/search', methods=['GET'])
    def search_locations():
        """Search for locations"""
        try:
            query = request.args.get('q', '')
            if len(query) < 2:
                return jsonify({'error': 'Query must be at least 2 characters'}), 400
            
            results = geocoding_api.get_coordinates(query, limit=10)
            
            formatted_results = []
            for result in results:
                formatted_results.append({
                    'city': result.get('name'),
                    'country': result.get('country'),
                    'latitude': result.get('lat'),
                    'longitude': result.get('lon'),
                    'state': result.get('state', '')
                })
            
            return jsonify({
                'results': formatted_results,
                'total': len(formatted_results)
            }), 200
        
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/location/search', methods=['POST'])
    def search_location_form():
        """Handle location form submission from frontend"""
        try:
            data = request.get_json()
            
            # Validate required fields
            place = data.get('place', '').strip()
            country = data.get('country', '').strip()
            state = data.get('state', '').strip()
            
            if not place or not country:
                return jsonify({
                    'success': False,
                    'error': 'Place and Country are required'
                }), 400
            
            # Try to find coordinates using geocoding
            results = geocoding_api.get_coordinates(place, country, limit=1)
            
            if not results:
                return jsonify({
                    'success': False,
                    'error': f'Location "{place}, {country}" not found'
                }), 404
            
            result = results[0]
            
            # Get or create location in database
            location = Location.query.filter_by(
                city=result.get('name'),
                country=result.get('country')
            ).first()
            
            if not location:
                location = Location(
                    city=result.get('name'),
                    country=result.get('country'),
                    latitude=result.get('lat'),
                    longitude=result.get('lon'),
                    timezone=result.get('timezone', 'UTC')
                )
                db.session.add(location)
                db.session.commit()
            
            # Fetch current weather for this location
            weather_data = weather_api.get_current_weather(location.latitude, location.longitude)
            parsed_data = weather_api.parse_current_weather(weather_data)
            
            if parsed_data:
                weather_entry = WeatherData(
                    location_id=location.id,
                    **parsed_data
                )
                uv_value = weather_api.get_uv_index(
                    location.latitude, 
                    location.longitude
                )
                weather_entry.uv_index = float(uv_value) if uv_value is not None else 0.0
                db.session.add(weather_entry)
                db.session.commit()
            
            return jsonify({
                'success': True,
                'message': f'Successfully found {location.city}, {location.country}',
                'location': {
                    'id': location.id,
                    'city': location.city,
                    'state': state,
                    'country': location.country,
                    'latitude': location.latitude,
                    'longitude': location.longitude,
                    'timezone': location.timezone
                },
                'weather': format_temperature_response(parsed_data) if parsed_data else None
            }), 200
        
        except Exception as e:
            return jsonify({
                'success': False,
                'error': f'Error processing location: {str(e)}'
            }), 500
    
    @app.route('/api/locations', methods=['GET'])
    def get_all_locations():
        """Get all saved locations from database"""
        try:
            locations = Location.query.all()
            return jsonify({
                'success': True,
                'total': len(locations),
                'locations': [loc.to_dict() for loc in locations]
            }), 200
        except Exception as e:
            return jsonify({
                'success': False,
                'error': str(e)
            }), 500
    
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'error': 'Endpoint not found'}), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({'error': 'Internal server error'}), 500
    
    return app

# For production use
if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
