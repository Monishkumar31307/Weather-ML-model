import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import axios from 'axios';

const Register = () => {
  const navigate = useNavigate();
  const [form, setForm] = useState({ username: '', email: '', password: '', confirmPassword: '' });
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!form.username || !form.email || !form.password) {
      setError('Please fill in all fields');
      return;
    }
    if (form.password.length < 6) {
      setError('Password must be at least 6 characters');
      return;
    }
    if (form.password !== form.confirmPassword) {
      setError('Passwords do not match');
      return;
    }
    setLoading(true);
    setError('');
    try {
      const res = await axios.post('http://localhost:5000/api/auth/register', {
        username: form.username,
        email: form.email,
        password: form.password
      });
      if (res.data.success) {
        setSuccess('Registration successful! Redirecting to login...');
        setTimeout(() => navigate('/login'), 1500);
      }
    } catch (err) {
      setError(err.response?.data?.error || 'Registration failed. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={styles.page}>
      <div style={styles.container}>
        <Link to="/" style={styles.backLink}>← Back to Home</Link>
        <div style={styles.card}>
          <div style={styles.header}>
            <span style={{ fontSize: '3rem' }}>🌍</span>
            <h1 style={styles.title}>Create Account</h1>
            <p style={styles.subtitle}>Join TempAI Intelligence</p>
          </div>

          {error && <div style={styles.error}>❌ {error}</div>}
          {success && <div style={styles.success}>✅ {success}</div>}

          <form onSubmit={handleSubmit} style={styles.form}>
            <div style={styles.group}>
              <label style={styles.label}>👤 Username</label>
              <input
                type="text"
                placeholder="Choose a username"
                value={form.username}
                onChange={(e) => { setForm({ ...form, username: e.target.value }); setError(''); }}
                style={styles.input}
              />
            </div>
            <div style={styles.group}>
              <label style={styles.label}>📧 Email</label>
              <input
                type="email"
                placeholder="Enter your email"
                value={form.email}
                onChange={(e) => { setForm({ ...form, email: e.target.value }); setError(''); }}
                style={styles.input}
              />
            </div>
            <div style={styles.group}>
              <label style={styles.label}>🔒 Password</label>
              <input
                type="password"
                placeholder="Min 6 characters"
                value={form.password}
                onChange={(e) => { setForm({ ...form, password: e.target.value }); setError(''); }}
                style={styles.input}
              />
            </div>
            <div style={styles.group}>
              <label style={styles.label}>🔒 Confirm Password</label>
              <input
                type="password"
                placeholder="Re-enter password"
                value={form.confirmPassword}
                onChange={(e) => { setForm({ ...form, confirmPassword: e.target.value }); setError(''); }}
                style={styles.input}
              />
            </div>
            <button type="submit" style={styles.btn} disabled={loading}>
              {loading ? '⏳ Creating account...' : '🚀 Sign Up'}
            </button>
          </form>

          <p style={styles.footer}>
            Already have an account? <Link to="/login" style={styles.link}>Login</Link>
          </p>
        </div>
      </div>
    </div>
  );
};

const styles = {
  page: {
    minHeight: '100vh',
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'center',
    padding: '2rem'
  },
  container: { width: '100%', maxWidth: '440px' },
  backLink: {
    color: '#94a3b8', textDecoration: 'none', fontSize: '0.9rem',
    display: 'block', marginBottom: '1.5rem'
  },
  card: {
    background: 'rgba(30, 41, 59, 0.7)',
    border: '1px solid rgba(102, 126, 234, 0.3)',
    borderRadius: '16px',
    padding: '2.5rem',
    boxShadow: '0 8px 32px rgba(102, 126, 234, 0.1)'
  },
  header: { textAlign: 'center', marginBottom: '2rem' },
  title: { fontSize: '1.8rem', fontWeight: '700', color: '#e2e8f0', margin: '0.5rem 0 0.25rem' },
  subtitle: { color: '#94a3b8', fontSize: '0.95rem' },
  error: {
    padding: '0.75rem 1rem', marginBottom: '1rem',
    background: 'rgba(239, 68, 68, 0.1)', border: '1px solid rgba(239, 68, 68, 0.5)',
    borderRadius: '8px', color: '#fca5a5', fontSize: '0.9rem'
  },
  success: {
    padding: '0.75rem 1rem', marginBottom: '1rem',
    background: 'rgba(34, 197, 94, 0.1)', border: '1px solid rgba(34, 197, 94, 0.5)',
    borderRadius: '8px', color: '#86efac', fontSize: '0.9rem'
  },
  form: { display: 'flex', flexDirection: 'column', gap: '1.1rem' },
  group: { display: 'flex', flexDirection: 'column' },
  label: { fontSize: '0.9rem', fontWeight: '600', color: '#cbd5e1', marginBottom: '0.5rem' },
  input: {
    padding: '0.8rem 1rem', borderRadius: '8px',
    border: '1px solid rgba(148, 163, 184, 0.3)',
    background: 'rgba(15, 23, 42, 0.5)', color: '#e2e8f0',
    fontSize: '0.95rem', outline: 'none'
  },
  btn: {
    padding: '0.85rem', borderRadius: '8px', border: 'none',
    background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
    color: 'white', fontSize: '1rem', fontWeight: '700', cursor: 'pointer',
    marginTop: '0.5rem'
  },
  footer: { textAlign: 'center', marginTop: '1.5rem', color: '#94a3b8', fontSize: '0.9rem' },
  link: { color: '#667eea', textDecoration: 'none', fontWeight: '600' }
};

export default Register;
