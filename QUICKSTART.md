# Quick Start Guide - Global Temperature Intelligence System

## 🚀 Getting Started (5 Minutes)

### Prerequisites
- Python 3.8+
- Node.js 14+
- Git
- OpenWeatherMap API key (free at https://openweathermap.org/api)

### Step 1: Setup Backend

```bash
# Clone/navigate to project
cd "C:\Users\monis\Downloads\Weather model ml\backend"

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
copy .env.example .env
# Edit .env and add your OpenWeatherMap API key
```

### Step 2: Initialize Database

```bash
# In backend directory with venv activated
python
>>> from app import create_app
>>> app = create_app()
>>> exit()
```

### Step 3: Start Backend Server

```bash
# In backend directory with venv activated
python app.py
```

You should see:
```
* Running on http://127.0.0.1:5000
* Press CTRL+C to quit
```

### Step 4: Setup Frontend

```bash
# In new terminal, navigate to frontend
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

The app will automatically open at `http://localhost:3000`

### Step 5: Test the System

1. **In browser** (http://localhost:3000):
   - Search for a city (e.g., "New York")
   - View current weather and 7-day forecast
   - Check temperature statistics

2. **Test API** (http://localhost:5000):
   - Health check: `http://localhost:5000/api/health`
   - Current weather: `http://localhost:5000/api/weather/current/NewYork/US`
   - Search: `http://localhost:5000/api/search?q=London`

## 📊 Run ML Training (Optional)

```bash
# Navigate to ml_models directory
cd ml_models

# Activate backend venv first
# Windows: ..\backend\venv\Scripts\activate

# Run training pipeline
python training_pipeline.py
```

This will:
- Generate synthetic training data
- Train LSTM model
- Train ARIMA model
- Train XGBoost model
- Show model performance comparison
- Detect temperature anomalies

## 🐳 Docker Setup (Advanced)

```bash
# From root directory
docker-compose up

# Services available:
# - Backend: http://localhost:5000
# - Frontend: http://localhost:3000
# - Database: localhost:5432
# - Cache: localhost:6379
```

## 📁 Project Structure Overview

```
Weather model ml/
├── backend/              # Flask REST API
│   ├── app.py           # Main application
│   ├── models.py        # Database models
│   ├── config.py        # Configuration
│   ├── weather_api.py   # API integrations
│   └── requirements.txt  # Dependencies
│
├── ml_models/           # Machine Learning
│   ├── temperature_predictor.py    # LSTM model
│   ├── advanced_models.py          # ARIMA, XGBoost
│   ├── training_pipeline.py        # Training script
│   └── data_collector.py           # Data collection
│
├── frontend/            # React UI
│   ├── src/
│   │   ├── App.js
│   │   ├── components/
│   │   ├── pages/
│   │   └── styles/
│   └── package.json
│
├── data/                # Stored data
├── .env                 # Environment variables
└── README.md            # Full documentation
```

## 🔑 API Examples

### Get Current Weather
```bash
curl "http://localhost:5000/api/weather/current/NewYork/US"
```

### Get 7-Day Forecast
```bash
curl "http://localhost:5000/api/weather/forecast/London/GB?days=7"
```

### Get ML Predictions
```bash
curl "http://localhost:5000/api/predictions/NewYork/US?days=7"
```

### Search Locations
```bash
curl "http://localhost:5000/api/search?q=Tokyo"
```

## ⚙️ Configuration

### Important Environment Variables

```
OPENWEATHER_API_KEY=your_api_key_here  ← Get from https://openweathermap.org/api
WEATHERAPI_KEY=your_api_key_here       ← Optional, from weatherapi.com
SECRET_KEY=your-secret-key-change-in-production
```

### Backend Config (app.py)
- Change `PREDICTION_DAYS` for forecast length (default: 7)
- Modify `HISTORICAL_DAYS` for training window (default: 60)
- Adjust model ensemble weights if needed

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Find and kill process on port 5000 (Windows)
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# For port 3000
netstat -ano | findstr :3000
taskkill /PID <PID> /F
```

### API Key Not Working
- Verify API key is valid at https://openweathermap.org/api
- Wait a few minutes after creating key
- Check .env file is in correct directory

### Database Error
```bash
# Reset database (Windows)
del weather_data.db
python app.py  # Recreates database
```

### Node modules Issue
```bash
# Clear npm cache
npm cache clean --force
rm -r node_modules
npm install
```

## 📚 Next Steps

1. **Customize Locations**: Modify which cities to monitor in `ml_models/data_collector.py`
2. **Adjust Models**: Tune hyperparameters in `ml_models/` files
3. **Deploy**: Follow production deployment guide in README.md
4. **Scale**: Switch from SQLite to PostgreSQL for production
5. **Monitor**: Set up logging and monitoring for alerts

## 🎓 Learning Resources

- **Flask**: https://flask.palletsprojects.com/
- **TensorFlow**: https://www.tensorflow.org/learn
- **React**: https://react.dev/
- **Statsmodels**: https://www.statsmodels.org/
- **XGBoost**: https://xgboost.readthedocs.io/

## 💬 Getting Help

1. Check terminal output for error messages
2. Review log files in `backend/logs/`
3. Check browser console (F12) for frontend errors
4. Refer to full README.md for detailed documentation

## ✅ Verification Checklist

- [ ] Python 3.8+ installed
- [ ] Node.js 14+ installed
- [ ] OpenWeatherMap API key obtained
- [ ] Backend running on port 5000
- [ ] Frontend running on port 3000
- [ ] Can search for cities
- [ ] Can view weather data
- [ ] Can see 7-day forecast

Congratulations! You now have a fully functional weather intelligence system! 🎉

---
**For full documentation, see README.md**
