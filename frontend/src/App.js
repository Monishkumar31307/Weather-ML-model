import React, { useState, useEffect } from 'react';
import { BrowserRouter, Routes, Route, Link, useNavigate } from 'react-router-dom';
import './styles/globals.css';
import Dashboard from './pages/Dashboard';
import Login from './pages/Login';
import Register from './pages/Register';

function App() {
  return (
    <BrowserRouter>
      <div className="app">
        <Routes>
          <Route path="/" element={<Landing />} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
          <Route path="/dashboard" element={<Dashboard />} />
        </Routes>
      </div>
    </BrowserRouter>
  );
}

const Landing = () => {
  const navigate = useNavigate();
  const [user, setUser] = useState(null);

  useEffect(() => {
    const stored = localStorage.getItem('tempai_user');
    if (stored) {
      try { setUser(JSON.parse(stored)); } catch {}
    }
  }, []);

  const handleLogout = () => {
    localStorage.removeItem('tempai_user');
    setUser(null);
  };

  return (
    <>
      <header style={styles.header}>
        <div className="container flex-between">
          <div style={styles.logo}>
            <span style={styles.logoIcon}>🌍</span>
            <h1 style={styles.logoText}>TempAI Intelligence</h1>
          </div>
          <nav style={styles.nav}>
            <Link to="/" style={styles.navLink}>Home</Link>
            <Link to="/dashboard" style={styles.navLink}>Dashboard</Link>
            <a href="#features" style={styles.navLink}>Features</a>
            <a href="#about" style={styles.navLink}>About</a>
            {user ? (
              <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
                <span style={{ color: '#667eea', fontWeight: 600, fontSize: '14px' }}>
                  👋 {user.username}
                </span>
                <button className="btn btn-secondary" onClick={handleLogout}>Logout</button>
              </div>
            ) : (
              <div style={{ display: 'flex', gap: '10px' }}>
                <button className="btn btn-secondary" onClick={() => navigate('/login')}>Login</button>
                <button className="btn btn-primary" onClick={() => navigate('/register')}>Sign Up</button>
              </div>
            )}
          </nav>
        </div>
      </header>

      <main>
        <section style={styles.hero}>
          <div className="container">
            <div style={styles.heroContent}>
              <h2 style={styles.heroTitle}>
                Global Real-Time <span className="gradient-text">Temperature Intelligence</span>
              </h2>
              <p style={styles.heroSubtitle}>
                AI-powered weather forecasting with machine learning predictions, anomaly detection,
                and real-time insights for every location on Earth.
              </p>
              <div style={styles.heroCTA}>
                <button
                  className="btn btn-primary"
                  style={{ fontSize: '16px', padding: '14px 36px' }}
                  onClick={() => navigate('/dashboard')}
                >
                  🌍 Open Dashboard
                </button>
                <button
                  className="btn btn-secondary"
                  style={{ fontSize: '16px', padding: '14px 36px' }}
                  onClick={() => navigate('/register')}
                >
                  Get Started Free
                </button>
              </div>
            </div>
          </div>
        </section>

        <section id="features" style={styles.features}>
          <div className="container">
            <h2 style={styles.sectionTitle}>Powerful Features</h2>
            <div style={styles.featureGrid}>
              {[
                { icon: '📊', title: 'Real-Time Data', desc: 'Live weather updates from global APIs' },
                { icon: '🤖', title: 'ML Predictions', desc: 'Advanced forecasting with LSTM & ARIMA' },
                { icon: '⚠️', title: 'Anomaly Detection', desc: 'Smart alerts for unusual patterns' },
                { icon: '📈', title: 'Analytics Dashboard', desc: 'Beautiful visualizations & insights' },
                { icon: '🌐', title: 'Global Coverage', desc: 'Monitor any location worldwide' },
                { icon: '⚡', title: 'High Performance', desc: 'Fast API with caching & optimization' }
              ].map((feature, idx) => (
                <div key={idx} className="card" style={styles.featureCard}>
                  <span style={styles.featureIcon}>{feature.icon}</span>
                  <h3 style={styles.featureTitle}>{feature.title}</h3>
                  <p style={styles.featureDesc}>{feature.desc}</p>
                </div>
              ))}
            </div>
          </div>
        </section>

        <section id="dashboard" style={styles.dashboardPreview}>
          <div className="container">
            <h2 style={styles.sectionTitle}>Analytics Dashboard</h2>
            <div style={styles.dashboardGrid}>
              <div className="card" style={{ ...styles.dashboardCard, gridColumn: 'span 2', cursor: 'pointer' }}
                onClick={() => navigate('/dashboard')}>
                <h3>🔍 Search Any Location</h3>
                <p style={styles.chartPlaceholder}>Click here to open the full weather dashboard with predictions</p>
              </div>
              <div className="card" style={styles.dashboardCard}>
                <h3>🌡️ Temperature</h3>
                <p style={{ fontSize: '32px', fontWeight: 'bold', color: '#667eea' }}>Real-time</p>
              </div>
              <div className="card" style={styles.dashboardCard}>
                <h3>💧 Humidity</h3>
                <p style={{ fontSize: '32px', fontWeight: 'bold', color: '#10b981' }}>Live Data</p>
              </div>
              <div className="card" style={styles.dashboardCard}>
                <h3>🌬️ Wind Speed</h3>
                <p style={{ fontSize: '32px', fontWeight: 'bold', color: '#f5576c' }}>Updated</p>
              </div>
              <div className="card" style={styles.dashboardCard}>
                <h3>📊 Predictions</h3>
                <p style={{ fontSize: '32px', fontWeight: 'bold', color: '#fbbf24' }}>ML Powered</p>
              </div>
            </div>
          </div>
        </section>

        <section id="about" style={styles.stats}>
          <div className="container">
            <div style={styles.statsGrid}>
              {[
                { label: 'Locations Monitored', value: '150+' },
                { label: 'Daily Forecasts', value: '10K+' },
                { label: 'Prediction Accuracy', value: '94%' },
                { label: 'Active Users', value: '5K+' }
              ].map((stat, idx) => (
                <div key={idx} style={styles.statItem}>
                  <p style={styles.statValue}>{stat.value}</p>
                  <p style={styles.statLabel}>{stat.label}</p>
                </div>
              ))}
            </div>
          </div>
        </section>
      </main>

      <footer style={styles.footer}>
        <div className="container">
          <div style={styles.footerGrid}>
            <div>
              <h4>TempAI Intelligence</h4>
              <p>Global weather intelligence powered by AI</p>
            </div>
            <div>
              <h5>Navigation</h5>
              <ul style={styles.footerLinks}>
                <li><Link to="/dashboard">Dashboard</Link></li>
                <li><Link to="/login">Login</Link></li>
                <li><Link to="/register">Sign Up</Link></li>
              </ul>
            </div>
            <div>
              <h5>Features</h5>
              <ul style={styles.footerLinks}>
                <li><a href="#features">All Features</a></li>
                <li><a href="#about">About Us</a></li>
              </ul>
            </div>
          </div>
          <div style={styles.footerBottom}>
            <p>&copy; 2026 TempAI Intelligence. All rights reserved.</p>
          </div>
        </div>
      </footer>
    </>
  );
};

const styles = {
  header: {
    background: 'rgba(15, 23, 42, 0.8)',
    backdropFilter: 'blur(10px)',
    borderBottom: '1px solid rgba(148, 163, 184, 0.2)',
    padding: '1rem 0',
    position: 'sticky',
    top: 0,
    zIndex: 100
  },
  logo: { display: 'flex', alignItems: 'center', gap: '12px' },
  logoIcon: { fontSize: '28px' },
  logoText: {
    fontSize: '24px', fontWeight: '700', margin: 0,
    background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
    WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent', backgroundClip: 'text'
  },
  nav: { display: 'flex', alignItems: 'center', gap: '1.5rem' },
  navLink: { color: '#e2e8f0', fontSize: '14px', fontWeight: '500', transition: 'color 0.3s', textDecoration: 'none' },
  hero: { padding: '6rem 0', textAlign: 'center' },
  heroContent: { maxWidth: '800px', margin: '0 auto' },
  heroTitle: { fontSize: '3.5rem', fontWeight: '800', lineHeight: '1.1', marginBottom: '1.5rem', color: '#e2e8f0' },
  heroSubtitle: { fontSize: '1.2rem', color: '#cbd5e1', marginBottom: '2rem', lineHeight: '1.8' },
  heroCTA: { display: 'flex', gap: '1rem', justifyContent: 'center', flexWrap: 'wrap' },
  features: { padding: '4rem 0', background: 'linear-gradient(180deg, transparent 0%, rgba(102, 126, 234, 0.05) 100%)' },
  sectionTitle: { fontSize: '2.5rem', fontWeight: '700', textAlign: 'center', marginBottom: '3rem', color: '#e2e8f0' },
  featureGrid: { display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(250px, 1fr))', gap: '2rem' },
  featureCard: { textAlign: 'center' },
  featureIcon: { fontSize: '3rem', display: 'block', marginBottom: '1rem' },
  featureTitle: { fontSize: '1.2rem', fontWeight: '600', marginBottom: '0.5rem', color: '#e2e8f0' },
  featureDesc: { color: '#cbd5e1', fontSize: '0.95rem' },
  dashboardPreview: { padding: '4rem 0' },
  dashboardGrid: { display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(250px, 1fr))', gap: '2rem' },
  dashboardCard: { textAlign: 'center' },
  chartPlaceholder: { color: '#94a3b8', fontSize: '1.1rem', padding: '2rem 0' },
  stats: { padding: '4rem 0', background: 'linear-gradient(135deg, rgba(102, 126, 234, 0.1) 0%, rgba(118, 75, 162, 0.1) 100%)' },
  statsGrid: { display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '2rem' },
  statItem: { textAlign: 'center', padding: '2rem' },
  statValue: { fontSize: '2.5rem', fontWeight: '700', color: '#667eea', margin: 0 },
  statLabel: { color: '#cbd5e1', fontSize: '0.95rem', marginTop: '0.5rem' },
  footer: { background: 'rgba(15, 23, 42, 0.8)', borderTop: '1px solid rgba(148, 163, 184, 0.2)', padding: '3rem 0 1rem' },
  footerGrid: { display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '2rem', marginBottom: '2rem' },
  footerLinks: { listStyle: 'none', padding: 0 },
  footerBottom: { textAlign: 'center', paddingTop: '2rem', borderTop: '1px solid rgba(148, 163, 184, 0.2)', color: '#94a3b8', fontSize: '0.9rem' }
};

export default App;
