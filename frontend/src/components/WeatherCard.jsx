import React, { useState, useEffect } from 'react';
import axios from 'axios';

const WeatherCard = ({ city, country, onFetch }) => {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const fetchWeather = async () => {
    if (!city || !country) return;
    try {
      setLoading(true);
      setError(null);
      const response = await axios.get(
        `http://localhost:5000/api/weather/current/${encodeURIComponent(city)}/${encodeURIComponent(country)}`
      );
      setData(response.data);
      if (onFetch) onFetch(response.data);
    } catch (err) {
      setError(err.response?.data?.error || err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchWeather();
  }, [city, country]);

  if (loading) return <div style={styles.loading}>Loading weather...</div>;
  if (error) return <div style={styles.error}>{error}</div>;
  if (!data || !data.current) return null;

  const w = data.current;
  const conditions = w.conditions || [];

  return (
    <div style={styles.card}>
      <h2 style={{ color: '#e2e8f0', marginBottom: '0.5rem' }}>{city}, {country}</h2>
      <div style={styles.temperature}>
        <span style={styles.tempValue}>{Math.round(w.temperature)}°C</span>
        <span style={{ fontSize: '3rem' }}>{getEmoji(w.main)}</span>
      </div>
      <p style={{ color: '#cbd5e1', textTransform: 'capitalize', marginBottom: '0.75rem' }}>{w.description}</p>
      <div style={{ display: 'flex', gap: '6px', flexWrap: 'wrap', marginBottom: '1rem' }}>
        {conditions.map((c, i) => (
          <span key={i} style={{
            background: `${c.color}22`, border: `1px solid ${c.color}66`, color: c.color,
            padding: '3px 10px', borderRadius: '16px', fontSize: '0.8rem', fontWeight: '600'
          }}>
            {c.emoji} {c.type}
          </span>
        ))}
      </div>
      <div style={styles.details}>
        <div style={styles.detailItem}><span style={styles.label}>Feels Like</span><span style={styles.value}>{Math.round(w.feels_like)}°C</span></div>
        <div style={styles.detailItem}><span style={styles.label}>Humidity</span><span style={styles.value}>{w.humidity}%</span></div>
        <div style={styles.detailItem}><span style={styles.label}>Pressure</span><span style={styles.value}>{w.pressure} hPa</span></div>
      </div>
      <button onClick={fetchWeather} style={styles.refreshBtn}>🔄 Refresh</button>
    </div>
  );
};

const getEmoji = (main) => {
  const map = { 'Clear': '☀️', 'Clouds': '☁️', 'Rain': '🌧️', 'Thunderstorm': '⛈️', 'Snow': '❄️', 'Mist': '🌫️', 'Drizzle': '🌦️' };
  return map[main] || '🌤️';
};

const styles = {
  card: {
    background: 'rgba(30, 41, 59, 0.6)', backdropFilter: 'blur(10px)',
    border: '1px solid rgba(148, 163, 184, 0.2)', borderRadius: '12px', padding: '1.5rem'
  },
  temperature: { display: 'flex', alignItems: 'center', gap: '1rem', margin: '1rem 0' },
  tempValue: { fontSize: '3rem', fontWeight: 'bold', color: '#667eea' },
  details: { display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '1rem', marginBottom: '1rem' },
  detailItem: { display: 'flex', flexDirection: 'column' },
  label: { fontSize: '0.8rem', color: '#94a3b8', marginBottom: '0.25rem' },
  value: { fontSize: '1.1rem', fontWeight: '600', color: '#e2e8f0' },
  loading: { color: '#667eea', padding: '1rem' },
  error: { color: '#ef4444', padding: '1rem' },
  refreshBtn: {
    padding: '8px 16px', background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
    color: 'white', border: 'none', borderRadius: '8px', cursor: 'pointer', fontWeight: '600'
  }
};

export default WeatherCard;
