import React, { useState, useEffect } from 'react';
import axios from 'axios';

const LocationSearch = ({ onLocationSelect }) => {
  const [searchTerm, setSearchTerm] = useState('');
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);
  const [showResults, setShowResults] = useState(false);

  useEffect(() => {
    if (searchTerm.length < 2) { setResults([]); return; }
    const timer = setTimeout(async () => {
      try {
        setLoading(true);
        const res = await axios.get(`http://localhost:5000/api/search?q=${encodeURIComponent(searchTerm)}`);
        setResults(res.data.results || []);
        setShowResults(true);
      } catch { /* ignore */ } finally { setLoading(false); }
    }, 300);
    return () => clearTimeout(timer);
  }, [searchTerm]);

  const handleSelect = (loc) => {
    onLocationSelect({ city: loc.city, country: loc.country });
    setSearchTerm('');
    setShowResults(false);
  };

  return (
    <div style={{ position: 'relative', marginBottom: '2rem' }}>
      <div style={{ position: 'relative' }}>
        <input type="text" placeholder="🔍 Search for a city..."
          value={searchTerm} onChange={(e) => setSearchTerm(e.target.value)}
          style={{
            width: '100%', padding: '12px 15px', background: 'rgba(30, 41, 59, 0.6)',
            border: '1px solid rgba(148, 163, 184, 0.3)', borderRadius: '8px',
            color: '#e2e8f0', fontSize: '1rem'
          }}
        />
      </div>
      {showResults && results.length > 0 && (
        <div style={{
          position: 'absolute', top: '100%', left: 0, right: 0, zIndex: 100,
          background: 'rgba(15, 23, 42, 0.95)', border: '1px solid rgba(148, 163, 184, 0.2)',
          borderRadius: '0 0 8px 8px', maxHeight: '300px', overflowY: 'auto'
        }}>
          {results.slice(0, 8).map((r, idx) => (
            <div key={idx} onClick={() => handleSelect(r)} style={{
              display: 'flex', alignItems: 'center', padding: '12px 15px', cursor: 'pointer',
              borderBottom: '1px solid rgba(148, 163, 184, 0.1)'
            }}>
              <span style={{ marginRight: '12px' }}>📍</span>
              <div>
                <p style={{ margin: 0, fontWeight: '600', color: '#e2e8f0' }}>{r.city}</p>
                <p style={{ margin: 0, fontSize: '0.8rem', color: '#94a3b8' }}>{r.state ? `${r.state}, ` : ''}{r.country}</p>
              </div>
            </div>
          ))}
        </div>
      )}
      {loading && <div style={{ padding: '8px 15px', color: '#667eea', fontSize: '0.9rem' }}>Searching...</div>}
    </div>
  );
};

export default LocationSearch;
