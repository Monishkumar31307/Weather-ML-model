# API Documentation

## Base URL
```
http://localhost:5000/api
```

All responses are in JSON format with the following structure:

### Success Response
```json
{
  "status": "success",
  "data": { ... },
  "timestamp": "2024-02-21T10:30:00Z"
}
```

### Error Response
```json
{
  "error": "Error message",
  "code": 400,
  "timestamp": "2024-02-21T10:30:00Z"
}
```

---

## 🌤️ Weather Endpoints

### Get Current Weather
**Request**
```
GET /api/weather/current/{city}/{country}
```

**Parameters**
- `city` (string, required): City name
- `country` (string, required): Country code or name

**Example Request**
```bash
curl "http://localhost:5000/api/weather/current/NewYork/US"
```

**Response**
```json
{
  "location": {
    "id": 1,
    "city": "New York",
    "country": "United States",
    "latitude": 40.7128,
    "longitude": -74.0060,
    "timezone": "America/New_York"
  },
  "current": {
    "temperature": 22.5,
    "feels_like": 21.3,
    "humidity": 65.0,
    "pressure": 1013.0,
    "description": "Partly cloudy",
    "icon": "02d",
    "timestamp": "2024-02-21T10:30:00Z"
  },
  "season": "winter",
  "unix_timestamp": 1708424000
}
```

---

### Get Weather Forecast
**Request**
```
GET /api/weather/forecast/{city}/{country}
```

**Query Parameters**
- `days` (integer, optional): Number of days to forecast (default: 7, max: 14)

**Example Request**
```bash
curl "http://localhost:5000/api/weather/forecast/London/GB?days=7"
```

**Response**
```json
{
  "location": {
    "id": 2,
    "city": "London",
    "country": "United Kingdom",
    "latitude": 51.5074,
    "longitude": -0.1278
  },
  "forecast": [
    {
      "timestamp": "2024-02-22T10:30:00Z",
      "temperature": 18.5,
      "temp_min": 16.2,
      "temp_max": 20.1,
      "humidity": 72.0,
      "wind_speed": 8.5,
      "description": "Rainy",
      "icon": "09d",
      "precipitation": 2.5
    },
    ...
  ],
  "days_ahead": 7,
  "timezone": "Europe/London"
}
```

---

### Get Historical Weather Data
**Request**
```
GET /api/weather/historical/{location_id}
```

**Query Parameters**
- `days` (integer, optional): Days of history to retrieve (default: 30, max: 365)

**Path Parameters**
- `location_id` (integer): Location ID

**Example Request**
```bash
curl "http://localhost:5000/api/weather/historical/1?days=30"
```

**Response**
```json
{
  "location": { ... },
  "historical_data": [
    {
      "id": 1,
      "location_id": 1,
      "timestamp": "2024-01-22T10:30:00Z",
      "temp_current": 22.5,
      "temp_min": 19.0,
      "temp_max": 25.0,
      "humidity": 65.0,
      "pressure": 1013.0,
      "wind_speed": 5.2,
      "description": "Clear sky",
      ...
    },
    ...
  ],
  "days_back": 30
}
```

---

## 🤖 Prediction Endpoints

### Get Temperature Predictions
**Request**
```
GET /api/predictions/{city}/{country}
```

**Query Parameters**
- `days` (integer, optional): Days to predict (default: 7)

**Example Request**
```bash
curl "http://localhost:5000/api/predictions/Tokyo/JP?days=7"
```

**Response**
```json
{
  "location": { ... },
  "predictions": [
    {
      "id": 1,
      "prediction_date": "2024-02-22T10:30:00Z",
      "lstm_prediction": 22.5,
      "arima_prediction": 22.3,
      "rf_prediction": 22.6,
      "xgboost_prediction": 22.4,
      "ensemble_prediction": 22.45,
      "lower_bound": 20.5,
      "upper_bound": 24.5,
      "confidence": 0.92,
      "is_anomaly": false,
      "anomaly_score": 0.15,
      "mape": 2.5,
      "rmse": 1.8
    },
    ...
  ],
  "days_ahead": 7,
  "model_ensemble": true,
  "confidence_level": 0.85
}
```

---

## 📊 Analytics Endpoints

### Get Temperature Statistics
**Request**
```
GET /api/statistics/{location_id}
```

**Query Parameters**
- `days` (integer, optional): Analysis period (default: 30)

**Example Request**
```bash
curl "http://localhost:5000/api/statistics/1?days=30"
```

**Response**
```json
{
  "location": { ... },
  "statistics": {
    "temperature": {
      "avg": 20.5,
      "max": 28.3,
      "min": 12.1,
      "std_dev": 3.2
    },
    "humidity": {
      "avg": 65.0,
      "max": 95.0,
      "min": 35.0
    },
    "wind": {
      "avg": 8.5,
      "max": 25.0,
      "min": 1.0
    },
    "data_points": 720,
    "days": 30
  }
}
```

---

### Get Anomaly Alerts
**Request**
```
GET /api/anomalies/{location_id}
```

**Query Parameters**
- `days` (integer, optional): Lookback period (default: 30)

**Example Request**
```bash
curl "http://localhost:5000/api/anomalies/1?days=30"
```

**Response**
```json
{
  "location": { ... },
  "anomalies": [
    {
      "id": 1,
      "location_id": 1,
      "alert_type": "extreme_temperature",
      "severity": "high",
      "message": "Temperature dropped 15°C in 24 hours",
      "anomaly_value": 5.2,
      "expected_range": "18°C to 25°C",
      "is_resolved": false,
      "created_at": "2024-02-20T10:30:00Z",
      "resolved_at": null
    },
    ...
  ],
  "total_anomalies": 3
}
```

---

### Get Model Performance Metrics
**Request**
```
GET /api/model-metrics
```

**Example Request**
```bash
curl "http://localhost:5000/api/model-metrics"
```

**Response**
```json
{
  "metrics": [
    {
      "id": 1,
      "model_name": "LSTM",
      "version": "1.0.0",
      "accuracy": 0.94,
      "precision": 0.92,
      "recall": 0.91,
      "f1_score": 0.915,
      "mae": 2.1,
      "mse": 5.8,
      "rmse": 2.41,
      "training_time": 45.3,
      "last_trained": "2024-02-21T10:30:00Z"
    },
    ...
  ],
  "total_models": 4
}
```

---

## 📍 Location Endpoints

### Get All Locations
**Request**
```
GET /api/locations
```

**Example Request**
```bash
curl "http://localhost:5000/api/locations"
```

**Response**
```json
{
  "locations": [
    {
      "id": 1,
      "city": "New York",
      "country": "United States",
      "latitude": 40.7128,
      "longitude": -74.0060,
      "timezone": "America/New_York"
    },
    ...
  ],
  "total": 10
}
```

---

### Add Location to Monitor
**Request**
```
POST /api/locations
```

**Request Body**
```json
{
  "city": "Paris",
  "country": "France"
}
```

**Example Request**
```bash
curl -X POST "http://localhost:5000/api/locations" \
  -H "Content-Type: application/json" \
  -d '{"city": "Paris", "country": "France"}'
```

**Response (HTTP 201)**
```json
{
  "message": "Location added successfully",
  "location": {
    "id": 11,
    "city": "Paris",
    "country": "France",
    "latitude": 48.8566,
    "longitude": 2.3522,
    "timezone": "Europe/Paris"
  }
}
```

---

### Search Locations
**Request**
```
GET /api/search
```

**Query Parameters**
- `q` (string, required): Search query (min 2 characters)

**Example Request**
```bash
curl "http://localhost:5000/api/search?q=Tokyo"
```

**Response**
```json
{
  "results": [
    {
      "city": "Tokyo",
      "country": "Japan",
      "latitude": 35.6762,
      "longitude": 139.6503,
      "state": ""
    },
    {
      "city": "Tokyo",
      "country": "Italy",
      "latitude": 41.9028,
      "longitude": 12.4964,
      "state": "Lazio"
    },
    ...
  ],
  "total": 5
}
```

---

## 🔍 Other Endpoints

### Health Check
**Request**
```
GET /api/health
```

**Response**
```json
{
  "status": "healthy",
  "timestamp": "2024-02-21T10:30:00Z",
  "message": "Global Temperature Intelligence System is running"
}
```

---

## Error Codes

| Code | Error | Description |
|------|-------|-------------|
| 200 | OK | Request successful |
| 201 | Created | Resource created successfully |
| 400 | Bad Request | Invalid parameters |
| 404 | Not Found | Location or resource not found |
| 500 | Server Error | Internal server error |
| 502 | Bad Gateway | API service unavailable |

---

## Rate Limiting

- **General endpoints**: 10 requests/second
- **API endpoints**: 30 requests/second
- **Search**: 5 requests/second

---

## Authentication (Future)

Currently, the API is open. In production, implement:

```bash
curl -H "Authorization: Bearer YOUR_API_TOKEN" \
  "http://localhost:5000/api/weather/current/NewYork/US"
```

---

## Example Workflows

### 1. Get Weather and Predictions for a City
```bash
# Get current weather
curl "http://localhost:5000/api/weather/current/NewYork/US"

# Get 7-day forecast
curl "http://localhost:5000/api/weather/forecast/NewYork/US"

# Get ML predictions
curl "http://localhost:5000/api/predictions/NewYork/US"
```

### 2. Monitor Multiple Locations
```bash
# Search for cities
curl "http://localhost:5000/api/search?q=London"

# Add to monitoring
curl -X POST "http://localhost:5000/api/locations" \
  -H "Content-Type: application/json" \
  -d '{"city": "London", "country": "GB"}'

# Check historical data
curl "http://localhost:5000/api/weather/historical/1?days=30"
```

### 3. Analyze Temperature Trends
```bash
# Get statistics
curl "http://localhost:5000/api/statistics/1"

# Check anomalies
curl "http://localhost:5000/api/anomalies/1"

# Compare model performance
curl "http://localhost:5000/api/model-metrics"
```

---

## Response Headers

All responses include:
```
Content-Type: application/json
Access-Control-Allow-Origin: *
Cache-Control: max-age=300
X-RateLimit-Limit: 10
X-RateLimit-Remaining: 9
X-RateLimit-Reset: 1708424300
```

---

## Pagination (Future)

Future versions will support:
```bash
GET /api/weather/historical/1?page=1&limit=100&sort=timestamp&order=desc
```

---

For more details, see the full project documentation in [README.md](README.md)
