"""
Development Configuration and Utilities
Setup guide for developers working on this project
"""

# ==================== Development Setup ====================

## Prerequisites
- Python 3.8+ 
- Node.js 14+
- PostgreSQL 12+ (optional, SQLite used by default)
- Git

## Initial Setup

### Backend Setup
```bash
cd backend
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
cp ..\.env.example .env
# Edit .env with your API keys
```

### Frontend Setup
```bash
cd frontend
npm install
npm start
```

### Running Development Servers
```bash
# Terminal 1 - Backend
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
python app.py

# Terminal 2 - Frontend
cd frontend
npm start
```

## Development Workflow

### Code Style
- Python: PEP 8 (use `black` for formatting)
- JavaScript: ESLint and Prettier
- Commit messages: Conventional Commits

### Testing
```bash
# Backend tests
cd backend
pytest tests/

# Frontend tests
cd frontend
npm test
```

### Database Migrations
```bash
# Create new migration
flask db migrate -m "Description"

# Apply migrations
flask db upgrade
```

## File Organization

```
backend/
├── app.py               # Main Flask application
├── models.py            # Database models
├── config.py            # Configuration
├── weather_api.py       # External API integration
├── utils.py             # Utility functions
├── requirements.txt     # Dependencies
└── tests/               # Unit tests

ml_models/
├── temperature_predictor.py    # LSTM implementation
├── advanced_models.py          # ARIMA, XGBoost, Ensemble
├── training_pipeline.py        # Training script
├── data_collector.py           # Data collection
├── data_preprocessing.py       # Data processing
└── predict.py                  # Prediction generation

frontend/
├── public/              # Static assets
├── src/
│   ├── App.js          # Main component
│   ├── components/     # Reusable components
│   ├── pages/          # Page components
│   ├── styles/         # CSS files
│   └── index.js        # Entry point
├── package.json        # npm dependencies
└── .gitignore         # Git ignore rules
```

## Common Development Tasks

### Add a New API Endpoint
1. Define route in `backend/app.py`
2. Create database model if needed in `backend/models.py`
3. Add tests in `backend/tests/test_routes.py`
4. Document in `API_DOCS.md`

### Train a New Model
1. Prepare data in `ml_models/data_preprocessing.py`
2. Implement model in `ml_models/temperature_predictor.py`
3. Add to training pipeline in `ml_models/training_pipeline.py`
4. Test predictions with synthetic data

### Add a New Frontend Component
1. Create component in `frontend/src/components/`
2. Define styles in component or `frontend/src/styles/`
3. Import and use in page components
4. Add responsive styles for mobile

## Debugging

### Backend Debugging
```python
# Use Flask debug mode
FLASK_ENV=development
FLASK_DEBUG=1
python app.py

# Use debugger in VSCode
# Add breakpoint() in code
# Or install debugpy: pip install debugpy
```

### Frontend Debugging
- Use DevTools (F12)
- React DevTools extension
- Redux DevTools for state management
- Network tab to inspect API calls

### Database Debugging
```python
# Connect to database
python
>>> from app import db
>>> from models import Location
>>> locations = Location.query.all()
>>> for loc in locations: print(loc.city)
```

## Performance Profiling

### Backend Profiling
```python
from flask_profiler import Profiler
profiler = Profiler()
profiler.init_app(app)
```

### Frontend Profiling
- React Profiler in DevTools
- Lighthouse audit
- Chrome DevTools Performance tab

## Git Workflow

### Branch Naming
- Feature: `feature/description`
- Bug fix: `bugfix/description`
- Documentation: `docs/description`

### Commit Guidelines
```
<type>: <subject>
<body>
<footer>

Types: feat, fix, docs, style, refactor, test, chore
```

## Building for Production

### Backend Build
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:create_app()
```

### Frontend Build
```bash
npm run build
# Creates optimized production build in /build directory
```

## Troubleshooting

### Issue: "ModuleNotFoundError"
```bash
# Reinstall dependencies
pip install -r requirements.txt

# Or reinstall specific module
pip install <module-name>
```

### Issue: "Port already in use"
```bash
# Kill process on port
# Windows:
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# macOS/Linux:
lsof -ti:5000 | xargs kill
```

### Issue: "CORS error"
- Check CORS configuration in `backend/config.py`
- Ensure frontend URL is in `CORS_ORIGINS`
- Clear browser cache

### Issue: "Database locked"
```bash
# Restart Flask application
# Delete .db file if using SQLite:
rm backend/weather_data.db
python backend/app.py
```

## Environment Variables Reference

```bash
# API Configuration
OPENWEATHER_API_KEY=your_api_key_here
WEATHERAPI_KEY=optional_alternative_api_key

# Flask
FLASK_ENV=development
FLASK_DEBUG=1
SECRET_KEY=dev-key-change-in-production

# Database
DATABASE_URL=sqlite:///weather_data.db
# or for PostgreSQL:
# DATABASE_URL=postgresql://user:password@localhost:5432/weather_db

# Frontend
REACT_APP_API_URL=http://localhost:5000
REACT_APP_ENVIRONMENT=development

# ML Models
PREDICTION_DAYS=7
HISTORICAL_DAYS=60
MODEL_PATH=ml_models/trained_models/
DATA_PATH=data/
```

## Code Examples

### Creating a Location
```python
from models import db, Location

location = Location(
    city='Paris',
    country='France',
    latitude=48.8566,
    longitude=2.3522,
    timezone='Europe/Paris'
)
db.session.add(location)
db.session.commit()
```

### Fetching Weather Data
```python
from weather_api import WeatherAPIClient

client = WeatherAPIClient()
data = client.get_current_weather(48.8566, 2.3522)
parsed = client.parse_current_weather(data)
print(f"Temperature: {parsed['temp_current']}°C")
```

### Creating React Component
```jsx
import React, { useState } from 'react';

const WeatherWidget = ({ city }) => {
  const [data, setData] = useState(null);
  
  useEffect(() => {
    fetch(`http://localhost:5000/api/weather/current/${city}/US`)
      .then(r => r.json())
      .then(d => setData(d));
  }, [city]);
  
  return <div>{data?.current?.temperature}°C</div>;
};

export default WeatherWidget;
```

## Resources

- Flask Documentation: https://flask.palletsprojects.com/
- React Documentation: https://react.dev/
- SQLAlchemy ORM: https://docs.sqlalchemy.org/
- TensorFlow: https://www.tensorflow.org/
- Statsmodels: https://www.statsmodels.org/

## Contributing

1. Create feature branch
2. Make changes
3. Write tests
4. Update documentation
5. Submit pull request

See CONTRIBUTING.md for detailed guidelines.
