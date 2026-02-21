import React, { useState, useEffect } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import axios from 'axios';
import { continents, countriesByContinent, statesByCountry, daysOfWeek } from '../data/locationData';

const API = 'http://localhost:5000';

const Dashboard = () => {
  const navigate = useNavigate();
  const [user, setUser] = useState(null);

  // Form state
  const [formData, setFormData] = useState({
    continent: '', country: '', countryCode: '', state: '', district: '',
    place: '', date: '', day: ''
  });
  const [selectedDays, setSelectedDays] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  // Dropdown options (cascading)
  const [countryOptions, setCountryOptions] = useState([]);
  const [stateOptions, setStateOptions] = useState([]);

  // Results
  const [weatherData, setWeatherData] = useState(null);
  const [forecastData, setForecastData] = useState([]);
  const [locationInfo, setLocationInfo] = useState(null);
  const [accuracyData, setAccuracyData] = useState(null);
  const [accuracyLoading, setAccuracyLoading] = useState(false);

  useEffect(() => {
    const stored = localStorage.getItem('tempai_user');
    if (stored) { try { setUser(JSON.parse(stored)); } catch {} }
  }, []);

  const handleLogout = () => {
    localStorage.removeItem('tempai_user');
    setUser(null);
    navigate('/');
  };

  // Cascading dropdown handlers
  const handleContinentChange = (e) => {
    const continent = e.target.value;
    const countries = countriesByContinent[continent] || [];
    setCountryOptions(countries);
    setStateOptions([]);
    setFormData(prev => ({ ...prev, continent, country: '', countryCode: '', state: '' }));
  };

  const handleCountryChange = (e) => {
    const selected = e.target.value;
    const countryObj = countryOptions.find(c => c.name === selected);
    const code = countryObj ? countryObj.code : '';
    const states = statesByCountry[code] || [];
    setStateOptions(states);
    setFormData(prev => ({ ...prev, country: selected, countryCode: code, state: '' }));
  };

  const handleStateChange = (e) => {
    setFormData(prev => ({ ...prev, state: e.target.value }));
  };

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    let updated = { ...formData, [name]: value };
    if (name === 'date' && value) {
      const d = new Date(value + 'T00:00:00');
      updated.day = d.toLocaleDateString('en-US', { weekday: 'long' });
    }
    setFormData(updated);
    setError('');
  };

  const toggleDay = (day) => {
    setSelectedDays(prev =>
      prev.includes(day) ? prev.filter(d => d !== day) : [...prev, day]
    );
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!formData.place.trim()) {
      setError('Please enter a city/place name');
      return;
    }
    setLoading(true);
    setError('');
    setSuccess('');
    setWeatherData(null);
    setForecastData([]);
    setAccuracyData(null);

    try {
      const res = await axios.post(`${API}/api/location/search`, {
        place: formData.place,
        state: formData.state,
        country: formData.countryCode || formData.country,
        district: formData.district,
        continent: formData.continent,
        date: formData.date,
        day: formData.day
      });

      if (res.data.success) {
        setSuccess(res.data.message);
        setWeatherData(res.data.weather);
        setForecastData(res.data.forecast || []);
        setLocationInfo(res.data.location);

        // Fetch prediction accuracy in background
        const loc = res.data.location;
        if (loc && loc.latitude && loc.longitude) {
          setAccuracyLoading(true);
          axios.post(`${API}/api/model/accuracy`, { lat: loc.latitude, lon: loc.longitude })
            .then(accRes => {
              if (accRes.data.success) setAccuracyData(accRes.data);
            })
            .catch(() => {})
            .finally(() => setAccuracyLoading(false));
        }
      }
    } catch (err) {
      setError(err.response?.data?.error || 'Error fetching weather data');
    } finally {
      setLoading(false);
    }
  };

  // Filter forecast by selected days of week
  const filteredForecast = selectedDays.length > 0
    ? forecastData.filter(f => selectedDays.includes(f.day_name))
    : forecastData;

  return (
    <div style={styles.page}>
      {/* Header */}
      <header style={styles.header}>
        <div className="container flex-between">
          <Link to="/" style={{ textDecoration: 'none', display: 'flex', alignItems: 'center', gap: '10px' }}>
            <span style={{ fontSize: '24px' }}>🌍</span>
            <h1 style={styles.logoText}>TempAI Dashboard</h1>
          </Link>
          <nav style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
            <Link to="/" style={styles.navLink}>Home</Link>
            {user ? (
              <>
                <span style={{ color: '#667eea', fontWeight: 600, fontSize: '14px' }}>👋 {user.username}</span>
                <button className="btn btn-secondary" onClick={handleLogout} style={{ padding: '6px 14px', fontSize: '13px' }}>Logout</button>
              </>
            ) : (
              <>
                <Link to="/login" style={styles.navLink}>Login</Link>
                <Link to="/register"><button className="btn btn-primary" style={{ padding: '6px 14px', fontSize: '13px' }}>Sign Up</button></Link>
              </>
            )}
          </nav>
        </div>
      </header>

      <main className="container" style={{ maxWidth: '1400px', padding: '2rem 20px' }}>
        {/* Search Form */}
        <div style={styles.formCard}>
          <h2 style={styles.formTitle}>🔍 Search Weather by Location</h2>

          {error && <div style={styles.errorMsg}>❌ {error}</div>}
          {success && <div style={styles.successMsg}>✅ {success}</div>}

          <form onSubmit={handleSubmit}>
            <div style={styles.formGrid}>
              {/* Continent */}
              <div style={styles.formGroup}>
                <label style={styles.label}>🌏 Continent</label>
                <select value={formData.continent} onChange={handleContinentChange} style={styles.select} disabled={loading}>
                  <option value="">-- Select Continent --</option>
                  {continents.map(c => <option key={c} value={c}>{c}</option>)}
                </select>
              </div>

              {/* Country */}
              <div style={styles.formGroup}>
                <label style={styles.label}>🏳️ Country</label>
                <select value={formData.country} onChange={handleCountryChange} style={styles.select} disabled={loading || !formData.continent}>
                  <option value="">-- Select Country --</option>
                  {countryOptions.map(c => <option key={c.code} value={c.name}>{c.name} ({c.code})</option>)}
                </select>
              </div>

              {/* State */}
              <div style={styles.formGroup}>
                <label style={styles.label}>📍 State / Province</label>
                {stateOptions.length > 0 ? (
                  <select value={formData.state} onChange={handleStateChange} style={styles.select} disabled={loading}>
                    <option value="">-- Select State --</option>
                    {stateOptions.map(s => <option key={s} value={s}>{s}</option>)}
                  </select>
                ) : (
                  <input type="text" name="state" placeholder="Type state name" value={formData.state}
                    onChange={handleInputChange} style={styles.input} disabled={loading} />
                )}
              </div>

              {/* District */}
              <div style={styles.formGroup}>
                <label style={styles.label}>🏘️ District (optional)</label>
                <input type="text" name="district" placeholder="Enter district"
                  value={formData.district} onChange={handleInputChange} style={styles.input} disabled={loading} />
              </div>

              {/* City / Place */}
              <div style={styles.formGroup}>
                <label style={styles.label}>🏙️ City / Place *</label>
                <input type="text" name="place" placeholder="Enter city name (required)"
                  value={formData.place} onChange={handleInputChange} style={styles.input} disabled={loading} />
              </div>

              {/* Date */}
              <div style={styles.formGroup}>
                <label style={styles.label}>📅 Date</label>
                <input type="date" name="date" value={formData.date}
                  onChange={handleInputChange} style={styles.input} disabled={loading} />
              </div>

              {/* Day (auto) */}
              <div style={styles.formGroup}>
                <label style={styles.label}>📆 Day</label>
                <input type="text" value={formData.day} readOnly placeholder="Auto-filled from date"
                  style={{ ...styles.input, opacity: 0.7, cursor: 'not-allowed' }} />
              </div>
            </div>

            {/* Day of week checkboxes */}
            <div style={{ marginTop: '1.5rem' }}>
              <label style={{ ...styles.label, marginBottom: '0.75rem', display: 'block' }}>
                📋 Filter Forecast by Days (select days to view)
              </label>
              <div style={styles.dayCheckboxes}>
                {daysOfWeek.map(day => (
                  <label key={day} style={{
                    ...styles.dayLabel,
                    ...(selectedDays.includes(day) ? styles.dayLabelActive : {})
                  }}>
                    <input type="checkbox" checked={selectedDays.includes(day)}
                      onChange={() => toggleDay(day)} style={{ display: 'none' }} />
                    {day.slice(0, 3)}
                  </label>
                ))}
                <button type="button" onClick={() => setSelectedDays(selectedDays.length === 7 ? [] : [...daysOfWeek])}
                  style={styles.selectAllBtn}>
                  {selectedDays.length === 7 ? 'Clear All' : 'Select All'}
                </button>
              </div>
            </div>

            <button type="submit" style={{ ...styles.submitBtn, ...(loading ? { opacity: 0.6 } : {}) }} disabled={loading}>
              {loading ? '⏳ Fetching Weather...' : '🌍 Get Weather & Predictions'}
            </button>
          </form>
        </div>

        {/* =================== RESULTS =================== */}

        {/* Current Weather */}
        {weatherData && (
          <div style={styles.resultCard}>
            <h3 style={styles.resultTitle}>
              🌡️ Current Weather — {locationInfo?.city}, {locationInfo?.country}
            </h3>
            <div style={styles.currentGrid}>
              <div style={styles.tempBig}>
                <span style={{ fontSize: '4rem', fontWeight: '800', color: '#667eea' }}>
                  {Math.round(weatherData.temperature)}°C
                </span>
                <p style={{ color: '#cbd5e1', textTransform: 'capitalize', fontSize: '1.1rem', margin: '0.5rem 0' }}>
                  {weatherData.description}
                </p>
                {/* Condition badges */}
                <div style={{ display: 'flex', gap: '8px', flexWrap: 'wrap', marginTop: '0.5rem' }}>
                  {(weatherData.conditions || []).map((c, i) => (
                    <span key={i} style={{
                      background: `${c.color}22`, border: `1px solid ${c.color}66`,
                      color: c.color, padding: '4px 12px', borderRadius: '20px',
                      fontSize: '0.85rem', fontWeight: '600'
                    }}>
                      {c.emoji} {c.type}
                    </span>
                  ))}
                </div>
              </div>
              <div style={styles.detailsGrid}>
                <DetailBox label="Feels Like" value={`${Math.round(weatherData.feels_like)}°C`} icon="🌡️" />
                <DetailBox label="Humidity" value={`${weatherData.humidity}%`} icon="💧" />
                <DetailBox label="Wind Speed" value={`${weatherData.wind_speed} m/s`} icon="🌬️" />
                <DetailBox label="Pressure" value={`${weatherData.pressure} hPa`} icon="📊" />
                <DetailBox label="Min Temp" value={`${Math.round(weatherData.temp_min)}°C`} icon="❄️" />
                <DetailBox label="Max Temp" value={`${Math.round(weatherData.temp_max)}°C`} icon="🔥" />
              </div>
            </div>
          </div>
        )}

        {/* Tomorrow Prediction */}
        {forecastData.length > 0 && (
          <div style={styles.resultCard}>
            <h3 style={styles.resultTitle}>🔮 Tomorrow's Prediction</h3>
            <TomorrowCard data={forecastData[0]} />
          </div>
        )}

        {/* Forecast */}
        {filteredForecast.length > 0 && (
          <div style={styles.resultCard}>
            <h3 style={styles.resultTitle}>
              📅 {selectedDays.length > 0 ? 'Filtered' : '7-Day'} Forecast
              {selectedDays.length > 0 && <span style={{ fontSize: '0.85rem', color: '#94a3b8', marginLeft: '8px' }}>
                ({selectedDays.map(d => d.slice(0, 3)).join(', ')})
              </span>}
            </h3>
            <div style={styles.forecastGrid}>
              {filteredForecast.map((day, idx) => (
                <ForecastCard key={idx} data={day} />
              ))}
            </div>
          </div>
        )}

        {/* Prediction Accuracy */}
        {(accuracyData || accuracyLoading) && (
          <div style={styles.resultCard}>
            <h3 style={styles.resultTitle}>📊 Prediction Accuracy</h3>
            {accuracyLoading ? (
              <p style={{ color: '#94a3b8', textAlign: 'center', padding: '2rem' }}>⏳ Training models & calculating accuracy...</p>
            ) : accuracyData ? (
              <div>
                <p style={{ color: '#94a3b8', fontSize: '0.85rem', marginBottom: '1rem' }}>
                  Trained on {accuracyData.data_points} forecast data points ({accuracyData.train_size} train / {accuracyData.test_size} test)
                </p>
                <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))', gap: '1rem' }}>
                  {Object.entries(accuracyData.models).map(([name, m]) => (
                    <AccuracyCard key={name} name={name} metrics={m} isBest={name === accuracyData.best_model} />
                  ))}
                </div>
                {accuracyData.best_model && (
                  <div style={{
                    marginTop: '1.25rem', padding: '1rem 1.5rem', borderRadius: '12px',
                    background: 'rgba(34, 197, 94, 0.1)', border: '1px solid rgba(34, 197, 94, 0.4)',
                    display: 'flex', alignItems: 'center', gap: '10px'
                  }}>
                    <span style={{ fontSize: '1.5rem' }}>🏆</span>
                    <span style={{ color: '#86efac', fontWeight: 700 }}>Best Model: {accuracyData.best_model}</span>
                    <span style={{ color: '#94a3b8', fontSize: '0.85rem', marginLeft: 'auto' }}>
                      MAE {accuracyData.models[accuracyData.best_model]?.mae}°C &nbsp;|&nbsp; R² {accuracyData.models[accuracyData.best_model]?.r2}
                    </span>
                  </div>
                )}
                <div style={{ marginTop: '1rem', padding: '1rem', borderRadius: '10px', background: 'rgba(15,23,42,0.5)', border: '1px solid rgba(148,163,184,0.15)' }}>
                  <p style={{ color: '#94a3b8', fontSize: '0.8rem', margin: 0, lineHeight: 1.6 }}>
                    <strong style={{ color: '#cbd5e1' }}>MAE</strong> = Avg error in °C (lower is better) &nbsp;·&nbsp;
                    <strong style={{ color: '#cbd5e1' }}>RMSE</strong> = Penalises large errors (lower is better) &nbsp;·&nbsp;
                    <strong style={{ color: '#cbd5e1' }}>MAPE</strong> = Error as % (below 5% = excellent) &nbsp;·&nbsp;
                    <strong style={{ color: '#cbd5e1' }}>R²</strong> = Variance explained (1.0 = perfect)
                  </p>
                </div>
              </div>
            ) : null}
          </div>
        )}

        {/* No results yet */}
        {!weatherData && !loading && (
          <div style={styles.emptyState}>
            <span style={{ fontSize: '4rem' }}>🌍</span>
            <h3 style={{ color: '#e2e8f0', marginTop: '1rem' }}>Search for a location</h3>
            <p style={{ color: '#94a3b8' }}>Select a continent, country, state, and enter a city to get weather data and predictions</p>
          </div>
        )}
      </main>
    </div>
  );
};

/* =================== Sub-components =================== */

const DetailBox = ({ label, value, icon }) => (
  <div style={{
    background: 'rgba(102, 126, 234, 0.08)', border: '1px solid rgba(102, 126, 234, 0.2)',
    borderRadius: '10px', padding: '1rem', textAlign: 'center'
  }}>
    <span style={{ fontSize: '1.5rem' }}>{icon}</span>
    <p style={{ color: '#94a3b8', fontSize: '0.8rem', margin: '0.25rem 0' }}>{label}</p>
    <p style={{ color: '#e2e8f0', fontSize: '1.15rem', fontWeight: '700', margin: 0 }}>{value}</p>
  </div>
);

const TomorrowCard = ({ data }) => {
  if (!data) return null;
  const conditions = data.conditions || [];
  return (
    <div style={{
      background: 'linear-gradient(135deg, rgba(102, 126, 234, 0.15), rgba(118, 75, 162, 0.15))',
      border: '1px solid rgba(102, 126, 234, 0.3)', borderRadius: '16px', padding: '2rem',
      display: 'flex', alignItems: 'center', gap: '2rem', flexWrap: 'wrap'
    }}>
      <div style={{ flex: 1, minWidth: '200px' }}>
        <p style={{ color: '#94a3b8', fontSize: '0.9rem', margin: '0 0 0.25rem' }}>{data.day_name}, {data.date}</p>
        <p style={{ fontSize: '3rem', fontWeight: '800', color: '#e2e8f0', margin: '0.5rem 0' }}>
          {Math.round(data.temp_max)}° / {Math.round(data.temp_min)}°C
        </p>
        <p style={{ color: '#cbd5e1', textTransform: 'capitalize', fontSize: '1.1rem' }}>{data.description}</p>
      </div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: '8px', alignItems: 'flex-start' }}>
        <p style={{ color: '#94a3b8', fontSize: '0.85rem', margin: '0 0 4px', fontWeight: 600 }}>Tomorrow will be:</p>
        {conditions.map((c, i) => (
          <span key={i} style={{
            background: `${c.color}33`, border: `2px solid ${c.color}`,
            color: c.color, padding: '8px 20px', borderRadius: '25px',
            fontSize: '1.1rem', fontWeight: '700'
          }}>
            {c.emoji} {c.type}
          </span>
        ))}
        <p style={{ color: '#94a3b8', fontSize: '0.85rem', margin: '4px 0 0' }}>
          💧 Humidity: {data.humidity}%
        </p>
      </div>
    </div>
  );
};

const ForecastCard = ({ data }) => {
  const conditions = data.conditions || [];
  const mainCondition = conditions[0] || { emoji: '🌤️', type: 'Clear', color: '#fbbf24' };
  return (
    <div style={{
      background: 'rgba(30, 41, 59, 0.6)', border: '1px solid rgba(148, 163, 184, 0.2)',
      borderRadius: '12px', padding: '1.25rem', textAlign: 'center',
      transition: 'all 0.3s'
    }}>
      <p style={{ color: '#94a3b8', fontSize: '0.8rem', margin: '0 0 0.25rem' }}>{data.day_name}</p>
      <p style={{ color: '#cbd5e1', fontSize: '0.75rem', margin: '0 0 0.5rem' }}>{data.date}</p>
      <span style={{ fontSize: '2.5rem', display: 'block' }}>{mainCondition.emoji}</span>
      <p style={{ fontSize: '1.15rem', fontWeight: '700', color: '#e2e8f0', margin: '0.5rem 0 0.25rem' }}>
        {Math.round(data.temp_max)}° / {Math.round(data.temp_min)}°
      </p>
      <span style={{
        background: `${mainCondition.color}22`, color: mainCondition.color,
        padding: '2px 10px', borderRadius: '12px', fontSize: '0.75rem', fontWeight: '600'
      }}>
        {mainCondition.type}
      </span>
      <p style={{ color: '#94a3b8', fontSize: '0.75rem', margin: '0.5rem 0 0' }}>
        💧 {data.humidity}%
      </p>
    </div>
  );
};

const AccuracyCard = ({ name, metrics, isBest }) => {
  const getGradeColor = (r2) => {
    if (r2 >= 0.85) return '#22c55e';
    if (r2 >= 0.6) return '#eab308';
    if (r2 >= 0.3) return '#f97316';
    return '#ef4444';
  };
  const gradeColor = getGradeColor(metrics.r2);
  const grade = metrics.r2 >= 0.85 ? 'Excellent' : metrics.r2 >= 0.6 ? 'Good' : metrics.r2 >= 0.3 ? 'Fair' : 'Needs Data';

  return (
    <div style={{
      background: isBest ? 'rgba(34, 197, 94, 0.08)' : 'rgba(15, 23, 42, 0.5)',
      border: `1px solid ${isBest ? 'rgba(34, 197, 94, 0.4)' : 'rgba(148, 163, 184, 0.2)'}`,
      borderRadius: '12px', padding: '1.25rem'
    }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.75rem' }}>
        <span style={{ color: '#e2e8f0', fontWeight: 700, fontSize: '1rem' }}>
          {name === 'ARIMA' ? '📈' : name === 'Random Forest' ? '🌳' : '⚡'} {name}
        </span>
        {isBest && <span style={{ background: 'rgba(34,197,94,0.2)', color: '#86efac', padding: '2px 10px', borderRadius: '12px', fontSize: '0.7rem', fontWeight: 700 }}>BEST</span>}
      </div>
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '0.5rem' }}>
        <div style={{ textAlign: 'center', padding: '0.5rem', borderRadius: '8px', background: 'rgba(102,126,234,0.08)' }}>
          <p style={{ color: '#94a3b8', fontSize: '0.7rem', margin: 0 }}>MAE</p>
          <p style={{ color: '#e2e8f0', fontSize: '1.1rem', fontWeight: 700, margin: '2px 0 0' }}>{metrics.mae}°C</p>
        </div>
        <div style={{ textAlign: 'center', padding: '0.5rem', borderRadius: '8px', background: 'rgba(102,126,234,0.08)' }}>
          <p style={{ color: '#94a3b8', fontSize: '0.7rem', margin: 0 }}>RMSE</p>
          <p style={{ color: '#e2e8f0', fontSize: '1.1rem', fontWeight: 700, margin: '2px 0 0' }}>{metrics.rmse}°C</p>
        </div>
        <div style={{ textAlign: 'center', padding: '0.5rem', borderRadius: '8px', background: 'rgba(102,126,234,0.08)' }}>
          <p style={{ color: '#94a3b8', fontSize: '0.7rem', margin: 0 }}>MAPE</p>
          <p style={{ color: '#e2e8f0', fontSize: '1.1rem', fontWeight: 700, margin: '2px 0 0' }}>{metrics.mape}%</p>
        </div>
        <div style={{ textAlign: 'center', padding: '0.5rem', borderRadius: '8px', background: `${gradeColor}11` }}>
          <p style={{ color: '#94a3b8', fontSize: '0.7rem', margin: 0 }}>R²</p>
          <p style={{ color: gradeColor, fontSize: '1.1rem', fontWeight: 700, margin: '2px 0 0' }}>{metrics.r2}</p>
        </div>
      </div>
      <p style={{ color: gradeColor, fontSize: '0.75rem', fontWeight: 600, textAlign: 'center', margin: '0.5rem 0 0' }}>{grade}</p>
    </div>
  );
};

/* =================== Styles =================== */

const styles = {
  page: { minHeight: '100vh', paddingBottom: '2rem' },
  header: {
    background: 'rgba(15, 23, 42, 0.8)', backdropFilter: 'blur(10px)',
    borderBottom: '1px solid rgba(148, 163, 184, 0.2)', padding: '0.75rem 0',
    position: 'sticky', top: 0, zIndex: 100
  },
  logoText: {
    fontSize: '20px', fontWeight: '700', margin: 0,
    background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
    WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent', backgroundClip: 'text'
  },
  navLink: { color: '#e2e8f0', fontSize: '14px', fontWeight: '500', textDecoration: 'none' },
  formCard: {
    background: 'rgba(30, 41, 59, 0.7)', border: '1px solid rgba(102, 126, 234, 0.3)',
    borderRadius: '16px', padding: '2rem', marginBottom: '2rem',
    boxShadow: '0 8px 32px rgba(102, 126, 234, 0.1)'
  },
  formTitle: { fontSize: '1.5rem', fontWeight: '700', color: '#e2e8f0', marginBottom: '1.5rem', textAlign: 'center' },
  formGrid: {
    display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))',
    gap: '1.25rem'
  },
  formGroup: { display: 'flex', flexDirection: 'column' },
  label: { fontSize: '0.85rem', fontWeight: '600', color: '#cbd5e1', marginBottom: '0.4rem' },
  input: {
    padding: '0.7rem 0.9rem', borderRadius: '8px',
    border: '1px solid rgba(148, 163, 184, 0.3)',
    background: 'rgba(15, 23, 42, 0.5)', color: '#e2e8f0',
    fontSize: '0.9rem', outline: 'none', transition: 'border-color 0.3s'
  },
  select: {
    padding: '0.7rem 0.9rem', borderRadius: '8px',
    border: '1px solid rgba(148, 163, 184, 0.3)',
    background: 'rgba(15, 23, 42, 0.5)', color: '#e2e8f0',
    fontSize: '0.9rem', outline: 'none', cursor: 'pointer',
    appearance: 'auto'
  },
  dayCheckboxes: {
    display: 'flex', gap: '8px', flexWrap: 'wrap', alignItems: 'center'
  },
  dayLabel: {
    padding: '6px 16px', borderRadius: '20px', cursor: 'pointer',
    border: '1px solid rgba(148, 163, 184, 0.3)',
    background: 'rgba(15, 23, 42, 0.5)', color: '#94a3b8',
    fontSize: '0.85rem', fontWeight: '600', transition: 'all 0.2s',
    userSelect: 'none'
  },
  dayLabelActive: {
    background: 'rgba(102, 126, 234, 0.3)', borderColor: '#667eea', color: '#e2e8f0'
  },
  selectAllBtn: {
    padding: '6px 14px', borderRadius: '20px', border: '1px dashed rgba(148, 163, 184, 0.4)',
    background: 'transparent', color: '#94a3b8', cursor: 'pointer',
    fontSize: '0.8rem', fontWeight: '500'
  },
  submitBtn: {
    width: '100%', padding: '0.9rem', marginTop: '1.5rem', borderRadius: '10px',
    border: 'none', background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
    color: 'white', fontSize: '1.05rem', fontWeight: '700', cursor: 'pointer',
    boxShadow: '0 4px 15px rgba(102, 126, 234, 0.4)', transition: 'all 0.3s'
  },
  errorMsg: {
    padding: '0.75rem 1rem', marginBottom: '1rem',
    background: 'rgba(239, 68, 68, 0.1)', border: '1px solid rgba(239, 68, 68, 0.5)',
    borderRadius: '8px', color: '#fca5a5', fontSize: '0.9rem'
  },
  successMsg: {
    padding: '0.75rem 1rem', marginBottom: '1rem',
    background: 'rgba(34, 197, 94, 0.1)', border: '1px solid rgba(34, 197, 94, 0.5)',
    borderRadius: '8px', color: '#86efac', fontSize: '0.9rem'
  },
  resultCard: {
    background: 'rgba(30, 41, 59, 0.6)', border: '1px solid rgba(148, 163, 184, 0.2)',
    borderRadius: '16px', padding: '2rem', marginBottom: '2rem'
  },
  resultTitle: { fontSize: '1.3rem', fontWeight: '700', color: '#e2e8f0', marginBottom: '1.5rem' },
  currentGrid: {
    display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '2rem', alignItems: 'center'
  },
  tempBig: { textAlign: 'center' },
  detailsGrid: {
    display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '0.75rem'
  },
  forecastGrid: {
    display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(140px, 1fr))', gap: '1rem'
  },
  emptyState: {
    textAlign: 'center', padding: '4rem 2rem',
    background: 'rgba(30, 41, 59, 0.4)', borderRadius: '16px',
    border: '1px dashed rgba(148, 163, 184, 0.3)'
  }
};

export default Dashboard;
