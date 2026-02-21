import React, { useState, useEffect } from 'react';
import axios from 'axios';

const Predictions = ({ locationId }) => {
  const [predictions, setPredictions] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  useEffect(() => {
    if (!locationId) return;
    const fetch = async () => {
      try {
        setLoading(true);
        setError(null);
        const res = await axios.get(`http://localhost:5000/api/predictions/${locationId}`);
        setPredictions(res.data);
      } catch (err) {
        setError(err.response?.data?.error || err.message);
      } finally {
        setLoading(false);
      }
    };
    fetch();
  }, [locationId]);

  if (loading) return <div style={{ color: '#667eea', padding: '1rem' }}>Loading predictions...</div>;
  if (error) return <div style={{ color: '#ef4444', padding: '1rem' }}>{error}</div>;
  if (!predictions || !predictions.predictions || !predictions.predictions.length) return null;

  return (
    <div style={styles.container}>
      <h3 style={{ color: '#e2e8f0', marginBottom: '0.5rem' }}>🤖 ML Predictions</h3>
      <div style={styles.confBar}>
        <div style={{ ...styles.confFill, width: `${(predictions.confidence_level || 0.87) * 100}%` }} />
      </div>
      <p style={{ fontSize: '0.85rem', color: '#cbd5e1', marginBottom: '1rem' }}>
        Confidence: {Math.round((predictions.confidence_level || 0.87) * 100)}%
      </p>
      <div style={styles.grid}>
        {predictions.predictions.slice(0, 7).map((p, idx) => {
          const conditions = p.conditions || [];
          return (
            <div key={idx} style={styles.card}>
              <p style={{ fontSize: '0.75rem', color: '#94a3b8', margin: '0 0 0.25rem' }}>{p.day_name}</p>
              <p style={{ fontSize: '0.7rem', color: '#64748b', margin: '0 0 0.5rem' }}>{p.date}</p>
              {p.ensemble_prediction != null && (
                <div style={{ marginBottom: '0.5rem' }}>
                  <span style={{ fontSize: '0.65rem', color: '#cbd5e1', textTransform: 'uppercase' }}>Ensemble</span>
                  <p style={{ fontSize: '1.2rem', fontWeight: 'bold', color: '#667eea', margin: 0 }}>
                    {Math.round(p.ensemble_prediction)}°C
                  </p>
                </div>
              )}
              <div style={{ display: 'flex', flexDirection: 'column', gap: '3px' }}>
                {conditions.map((c, i) => (
                  <span key={i} style={{
                    fontSize: '0.7rem', padding: '2px 6px', borderRadius: '8px',
                    background: `${c.color}22`, color: c.color, fontWeight: '600'
                  }}>
                    {c.emoji} {c.type}
                  </span>
                ))}
              </div>
              {p.is_anomaly && (
                <span style={{
                  display: 'inline-block', marginTop: '0.5rem', padding: '2px 6px',
                  background: 'rgba(239, 68, 68, 0.2)', color: '#fca5a5', borderRadius: '4px',
                  fontSize: '0.7rem', fontWeight: '600'
                }}>⚠️ Anomaly</span>
              )}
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
  confBar: {
    width: '100%', height: '8px', background: 'rgba(148, 163, 184, 0.2)',
    borderRadius: '4px', marginBottom: '0.5rem', overflow: 'hidden'
  },
  confFill: {
    height: '100%', background: 'linear-gradient(90deg, #667eea 0%, #764ba2 100%)',
    borderRadius: '4px', transition: 'width 0.3s'
  },
  grid: {
    display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(120px, 1fr))', gap: '0.75rem'
  },
  card: {
    background: 'rgba(102, 126, 234, 0.1)', border: '1px solid rgba(102, 126, 234, 0.3)',
    borderRadius: '8px', padding: '0.75rem', textAlign: 'center'
  }
};

export default Predictions;
