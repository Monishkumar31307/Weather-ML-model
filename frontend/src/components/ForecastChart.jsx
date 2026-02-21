import React, { useState, useEffect } from 'react';
import axios from 'axios';

const ForecastChart = ({ city, country }) => {
  const [forecast, setForecast] = useState(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (!city || !country) return;
    const fetchForecast = async () => {
      try {
        setLoading(true);
        const response = await axios.get(
          `http://localhost:5000/api/weather/forecast/${encodeURIComponent(city)}/${encodeURIComponent(country)}`
        );
        setForecast(response.data.forecast);
      } catch (error) {
        console.error('Forecast error:', error);
      } finally {
        setLoading(false);
      }
    };
    fetchForecast();
  }, [city, country]);

  if (loading) return <div style={{ color: '#667eea', padding: '1rem' }}>Loading forecast...</div>;
  if (!forecast || !forecast.length) return null;

  return (
    <div style={styles.container}>
      <h3 style={{ color: '#e2e8f0', marginBottom: '1rem' }}>📅 7-Day Forecast</h3>
      <div style={styles.grid}>
        {forecast.slice(0, 7).map((day, idx) => {
          const condition = (day.conditions || [])[0] || { emoji: '🌤️', type: 'Clear', color: '#fbbf24' };
          return (
            <div key={idx} style={styles.dayCard}>
              <p style={styles.dayName}>{day.day_name}</p>
              <p style={styles.date}>{day.date}</p>
              <span style={{ fontSize: '2rem', display: 'block', margin: '0.5rem 0' }}>{condition.emoji}</span>
              <p style={styles.tempRange}>{Math.round(day.temp_max)}° / {Math.round(day.temp_min)}°</p>
              <span style={{
                background: `${condition.color}22`, color: condition.color,
                padding: '2px 8px', borderRadius: '10px', fontSize: '0.7rem', fontWeight: '600'
              }}>
                {condition.type}
              </span>
              <p style={styles.humidity}>💧 {Math.round(day.humidity)}%</p>
            </div>
          );
        })}
      </div>
    </div>
  );
};

const styles = {
  container: {
    background: 'rgba(30, 41, 59, 0.6)', backdropFilter: 'blur(10px)',
    border: '1px solid rgba(148, 163, 184, 0.2)', borderRadius: '12px', padding: '1.5rem'
  },
  grid: {
    display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(110px, 1fr))', gap: '0.75rem'
  },
  dayCard: {
    background: 'rgba(102, 126, 234, 0.1)', border: '1px solid rgba(102, 126, 234, 0.2)',
    borderRadius: '8px', padding: '1rem', textAlign: 'center'
  },
  dayName: { fontSize: '0.85rem', color: '#e2e8f0', fontWeight: '600', margin: '0 0 0.15rem' },
  date: { fontSize: '0.75rem', color: '#94a3b8', margin: 0 },
  tempRange: { fontSize: '1rem', fontWeight: '600', color: '#e2e8f0', margin: '0.25rem 0' },
  humidity: { fontSize: '0.75rem', color: '#cbd5e1', margin: '0.5rem 0 0' }
};

export default ForecastChart;
