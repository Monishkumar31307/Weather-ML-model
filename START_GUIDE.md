# 🚀 WEATHER INTELLIGENCE SYSTEM - START GUIDE

## Step-by-Step Instructions to Start the Program

---

## ✅ STEP 1: Verify Backend is Running

Your **Backend is already running** on Port 5000!

### Check Backend Status:
```powershell
# In a PowerShell terminal, test the API:
curl http://localhost:5000/api/health
```

**Expected Response:**
```json
{
  "status": "healthy",
  "timestamp": "2026-02-21T11:30:00.000000",
  "message": "Global Temperature Intelligence System is running"
}
```

If you see this ✅ **Backend is working!**

---

## ✅ STEP 2: Start Frontend (React App)

### A. Open NEW PowerShell Terminal

Press `Windows + X`, then choose **Windows PowerShell** or **PowerShell**

### B. Navigate to Frontend Folder

```powershell
cd "C:\Users\monis\Downloads\Weather model ml\frontend"
```

Verify you're in the right folder:
```powershell
# You should see these files:
ls

# Output should show: package.json, node_modules, public, src, etc.
```

### C. Start React Development Server

```powershell
npm start
```

**Expected Output (after ~30-60 seconds):**
```
Compiled successfully!

You can now view weather-intelligence in the browser.

Local:            http://localhost:3000
On Your Network:  http://192.168.x.x:3000

Note that the development build is not optimized.
To create a production build, use npm run build.
```

---

## ✅ STEP 3: Access the Application

### Open in Browser

Once you see the above message, **open your browser** and go to:

```
http://localhost:3000
```

You should see the **Weather Intelligence Dashboard** with:
- ✅ Beautiful gradient header
- ✅ Real-time weather display
- ✅ 7-day forecast
- ✅ ML predictions
- ✅ Location search

---

## 📋 COMPLETE STARTUP CHECKLIST

```
Terminal 1 (Backend - Already Running):
✅ http://127.0.0.1:5000/api/health  → Check if working

Terminal 2 (Frontend - New):
☐ cd frontend
☐ npm start
☐ Wait for "Compiled successfully!"

Browser:
☐ Open http://localhost:3000
☐ See dashboard with weather data
```

---

## 🧪 VERIFY EVERYTHING IS WORKING

### Test 1: Health Check
```powershell
curl http://localhost:5000/api/health
```
**Should show:** `"status":"healthy"` ✅

### Test 2: Get Weather for a City
```powershell
curl "http://localhost:5000/api/weather/current/london/UK"
```
**Should show:** Weather data with temperature, humidity, etc. ✅

### Test 3: Frontend Access
```
Browser: http://localhost:3000
```
**Should show:** Beautiful weather dashboard with UI ✅

---

## 🔧 TROUBLESHOOTING

### Problem: Backend shows error
**Solution:**
```powershell
cd "C:\Users\monis\Downloads\Weather model ml\backend"
python app.py
```

### Problem: Frontend won't start (npm error)
**Solution:**
```powershell
cd "C:\Users\monis\Downloads\Weather model ml\frontend"
npm install
npm start
```

### Problem: Port 3000 already in use
**Solution:**
```powershell
# Kill process on port 3000 and try again
netstat -ano | findstr :3000
taskkill /PID <PID> /F
npm start
```

### Problem: API 401 error (unauthorized)
**Check your API key:**
```powershell
# Make sure .env file has your OpenWeatherMap key:
cat .env | findstr OPENWEATHER_API_KEY

# Should show: OPENWEATHER_API_KEY=750472b6d1e1c1eb66cbcaae57005349
```

---

## 📂 PROJECT STRUCTURE

```
Weather model ml/
├── backend/              ← Flask API (Port 5000) ✅ RUNNING
├── frontend/             ← React App (Port 3000) ⏳ START THIS
├── ml_models/            ← ML models (optional)
├── data/                 ← Data storage
├── .env                  ← API keys (configured)
└── docker-compose.yml    ← For production deployment
```

---

## 🎯 NEXT STEPS

### Option 1: Basic Usage (Current)
✅ Backend: http://localhost:5000
✅ Frontend: http://localhost:3000
✅ Search weather by location
✅ View forecasts and predictions

### Option 2: Train ML Models (Advanced)
```powershell
cd ml_models
python training_pipeline.py
```

### Option 3: Production Deployment
See `DEPLOYMENT.md` for AWS, GCP, Azure, Docker options

---

## 📞 QUICK REFERENCE

| Command | Purpose | Terminal |
|---------|---------|----------|
| `python app.py` | Start backend | 1 (Backend folder) |
| `npm start` | Start frontend | 2 (Frontend folder) |
| `curl http://localhost:5000/api/health` | Health check | 3 (Any) |
| `curl http://localhost:5000/api/weather/current/london/UK` | Get weather | 3 (Any) |

---

## ✅ YOUR SYSTEM IS READY!

**Status:**
- ✅ Backend: Running on http://127.0.0.1:5000
- ✅ API Keys: Configured (.env)
- ✅ Database: SQLite ready
- ⏳ Frontend: Ready to start (npm start)

**Follow Steps 2-3 above to complete startup!** 🚀

---

## 📖 NEED HELP?

- **API Documentation**: Read `API_DOCS.md`
- **Deployment**: Read `DEPLOYMENT.md`
- **Development**: Read `DEVELOPMENT.md`
- **Project Overview**: Read `README.md`
- **Quick Setup**: Read `QUICKSTART.md`

