# Backend API Endpoint Addition for Location Form
# Add this route to your app.py file after the existing routes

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
                weather_entry.uv_index = weather_api.get_uv_index(
                    location.latitude, 
                    location.longitude
                ) or 0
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
