# 📊 PostgreSQL + Location Form Setup Guide

## ✅ What Was Added

1. **PostgreSQL Support** - Complete database configuration
2. **Location Form** - 3 input fields + submit button
3. **Backend API** - New endpoint `/api/location/search` to save locations
4. **Database Integration** - All locations saved to PostgreSQL

---

## 🔧 SETUP INSTRUCTIONS

### **STEP 1: Install PostgreSQL**

**Download from:** https://www.postgresql.org/download/

**OR use Windows Package Manager:**
```powershell
# Using Chocolatey (if installed)
choco install postgresql

# OR using Windows installer from PostgreSQL website
# Then follow the installation wizard
```

**Set credentials during installation:**
- Username: `postgres`
- Password: `password` (you can change this)
- Port: `5432` (default)

---

### **STEP 2: Create Database**

After PostgreSQL is installed, open **pgAdmin** (comes with PostgreSQL):

1. **Right-click "Databases"** → **Create** → **Database**
2. **Name:** `weather_db`
3. **Owner:** `postgres`
4. **Click Save**

**OR use SQL command:**
```sql
CREATE DATABASE weather_db;
```

---

### **STEP 3: Update Backend Dependencies**

```powershell
cd "C:\Users\monis\Downloads\Weather model ml\backend"

# Install PostgreSQL driver
pip install psycopg2-binary

# Or reinstall all requirements
pip install -r requirements.txt
```

---

### **STEP 4: Verify .env Configuration**

Check your `.env` file has PostgreSQL connection:

```
DATABASE_URL=postgresql://postgres:password@localhost:5432/weather_db
```

**Change if needed:**
- `postgres` = your PostgreSQL username
- `password` = your PostgreSQL password
- `5432` = PostgreSQL port (default)
- `weather_db` = database name

---

### **STEP 5: Restart Backend**

```powershell
cd "C:\Users\monis\Downloads\Weather model ml\backend"

# Kill old process if running
taskkill /F /IM python.exe

# Restart
python app.py
```

Backend will automatically create all tables when it starts! ✅

---

## 🌐 How Location Form Works

### **Frontend Form (3 Fields):**
1. **Place / City** - City or place name
2. **State** - State/Province (optional)
3. **Country** - Country code (e.g., US, UK, IN)
4. **Submit Button** - "📍 Get Weather"

### **What Happens on Submit:**

1. **Form validates** - Place & Country required
2. **Sends to Backend API** → `POST /api/location/search`
3. **Backend geocodes** - Gets latitude/longitude from OpenWeatherMap
4. **Saves to PostgreSQL** - Stores location in `locations` table
5. **Fetches weather** - Gets current weather data
6. **Returns to frontend** - Displays weather results

### **Data Saved to Database:**

```sql
-- locations table
Location ID | City | Country | State | Latitude | Longitude
1           | London | UK    | England | 51.5074 | -0.1278
2           | Paris  | France| ...     | 48.8566 | 2.3522

-- weather_data table (for each location)
ID | Location_ID | Temperature | Humidity | Pressure | ...
1  | 1           | 15.5        | 72       | 1013.25  | ...
```

---

## 🧪 TEST THE SYSTEM

### **Test 1: Location Form Submission**

1. Go to http://localhost:3000
2. Enter in the form:
   - Place: `London`
   - State: `England` (optional)
   - Country: `UK`
3. Click **📍 Get Weather**
4. Should show weather data for London ✅

### **Test 2: Check Database**

**Open pgAdmin → weather_db → Tables:**
- `locations` - Your searched locations
- `weather_data` - Weather data for each location
- `temperature_prediction` - ML predictions
- `anomaly_alert` - Anomalies detected

### **Test 3: API Endpoint**

```powershell
# Get all saved locations
Invoke-WebRequest -Uri "http://localhost:5000/api/locations" -UseBasicParsing

# Submit new location
Invoke-WebRequest -Uri "http://localhost:5000/api/location/search" `
  -Method POST `
  -ContentType "application/json" `
  -Body '{"place":"Tokyo","state":"","country":"Japan"}' `
  -UseBasicParsing
```

---

## 📋 DATABASE SCHEMA

```
📊 LOCATIONS TABLE
├── id (Primary Key)
├── city (String)
├── country (String)
├── latitude (Float)
├── longitude (Float)
├── timezone (String)
└── created_at (DateTime)

📊 WEATHER_DATA TABLE
├── id (Primary Key)
├── location_id (Foreign Key → locations.id)
├── timestamp (DateTime)
├── temp_current (Float)
├── temp_min (Float)
├── temp_max (Float)
├── humidity (Float)
├── pressure (Float)
├── wind_speed (Float)
├── description (String)
└── created_at (DateTime)

📊 TEMPERATURE_PREDICTION TABLE
├── id (Primary Key)
├── location_id (Foreign Key)
├── timestamp (DateTime)
├── lstm_prediction (Float)
├── arima_prediction (Float)
├── ensemble_prediction (Float)
└── confidence (Float)
```

---

## 🔗 API ENDPOINTS

| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/api/location/search` | Save location & fetch weather |
| GET | `/api/locations` | Get all saved locations |
| GET | `/api/weather/current/{city}/{country}` | Get current weather |
| GET | `/api/weather/forecast/{city}/{country}` | Get 7-day forecast |
| GET | `/api/health` | Health check |

---

## 🛠️ TROUBLESHOOTING

### **Error: "could not translate host name"**
```
Solution: PostgreSQL not running or wrong host
1. Start PostgreSQL service
2. Check DATABASE_URL in .env
```

### **Error: "FATAL: Ident authentication failed"**
```
Solution: Wrong username/password
1. Check postgres username (default: postgres)
2. Check postgres password
3. Update DATABASE_URL
```

### **Error: "database weather_db does not exist"**
```
Solution: Create the database
1. Open pgAdmin
2. Create new database 'weather_db'
OR use SQL: CREATE DATABASE weather_db;
```

### **Frontend Form Not Submitting**
```
Solution: Backend not running or CORS issue
1. Make sure backend is running: python app.py
2. Check backend logs for errors
3. Verify API URL is correct
```

---

## 📱 COMPLETE WORKFLOW

```
User Interface:
┌─────────────────────────────────┐
│  Place: [London        ]        │
│  State: [England       ]        │
│  Country: [UK          ]        │
│  [📍 Get Weather Button]        │
└─────────────────────────────────┘
          ↓ Form Submit
    API Call (POST)
          ↓
Backend Processing:
├── Validate inputs ✓
├── Geocode location ✓
├── Check PostgreSQL for existing location
├── Save new location if needed ✓
├── Fetch weather from OpenWeatherMap API
├── Save weather data to PostgreSQL ✓
└── Return success response
          ↓
Frontend Display:
├── Show ✅ Success message
├── Display weather card
├── Show forecast
└── Update UI
          ↓
Database:
locations table:
  ID: 1, City: London, Country: UK, Lat: 51.5074, Lon: -0.1278

weather_data table:
  ID: 1, Location_ID: 1, Temp: 15.5°C, Humidity: 72%
```

---

## ✅ VERIFICATION CHECKLIST

- [ ] PostgreSQL installed and running
- [ ] Database `weather_db` created
- [ ] `.env` file has correct DATABASE_URL
- [ ] Backend dependencies installed (pip install -r requirements.txt)
- [ ] Backend running (python app.py)
- [ ] Frontend running (npm start)
- [ ] Can access http://localhost:3000
- [ ] Location form visible with 3 input fields
- [ ] Submit button works
- [ ] Weather data displays after submit
- [ ] pgAdmin shows data in locations table

---

## 🎉 YOU'RE ALL SET!

Your weather app now has:
- ✅ PostgreSQL database for persistent storage
- ✅ Location search form with validation
- ✅ Automatic weather fetching and storage
- ✅ Complete API integration
- ✅ Production-ready database schema

**Start using the app at:** http://localhost:3000 🚀

