# Deployment Guide

## Production Deployment Options

### 1. Docker Compose (Recommended for Small-Medium Scale)

```bash
# Build images
docker-compose build

# Start services
docker-compose up -d

# Check logs
docker-compose logs -f
```

Services will be available at:
- Frontend: http://localhost:3000
- Backend: http://localhost:5000
- Database: localhost:5432
- Cache: localhost:6379

### 2. AWS Deployment

#### Option A: Elastic Beanstalk

```bash
# Install EB CLI
pip install awsebcli

# Initialize
eb init -p docker weather-api-prod

# Create environment
eb create weather-api-prod

# Deploy
eb deploy

# Open in browser
eb open
```

#### Option B: EC2 + RDS + ECS

1. **Create RDS PostgreSQL instance**
   - Instance class: db.t3.micro (free tier eligible)
   - Storage: 20GB
   - Multi-AZ: Disabled (for cost)

2. **Create ECS Cluster**
   - Launch Type: EC2
   - Number of instances: 2
   - Instance type: t3.micro

3. **Push Docker images to ECR**
```bash
aws ecr create-repository --repository-name weather-api
docker tag weather-api:latest $ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com/weather-api:latest
docker push $ACCOUNT_ID.dkr.ecr.$REGION.amazonaws.com/weather-api:latest
```

### 3. Google Cloud Platform (GCP)

#### Using Cloud Run

```bash
# Authenticate
gcloud auth login

# Set project
gcloud config set project YOUR_PROJECT_ID

# Build and deploy backend
gcloud run deploy weather-api \
  --source . \
  --region us-central1 \
  --platform managed

# Deploy frontend to Firebase Hosting
firebase deploy
```

#### Using GKE (Kubernetes)

```bash
# Create cluster
gcloud container clusters create weather-cluster \
  --num-nodes 3 \
  --zone us-central1-a

# Push images
gcloud builds submit --tag gcr.io/$PROJECT_ID/weather-api

# Deploy with Kubernetes
kubectl apply -f k8s/
```

### 4. Azure Deployment

```bash
# Login to Azure
az login

# Create resource group
az group create --name weather-rg --location eastus

# Create App Service
az appservice plan create \
  --name weather-plan \
  --resource-group weather-rg \
  --sku B1 --is-linux

# Deploy from Docker Hub
az webapp create \
  --resource-group weather-rg \
  --plan weather-plan \
  --name weather-api \
  --deployment-container-image-name yourusername/weather-api:latest
```

### 5. Heroku Deployment

```bash
# Install Heroku CLI
curl https://cli.heroku.com/install.sh | sh

# Login
heroku login

# Create app
heroku create weather-intelligence-api

# Set environment variables
heroku config:set OPENWEATHER_API_KEY=your_key
heroku config:set FLASK_ENV=production

# Deploy
git push heroku main

# Open
heroku open
```

---

## Database Migration

### From SQLite to PostgreSQL

1. **Create PostgreSQL database on your cloud provider**

2. **Update environment variables**
```bash
DATABASE_URL=postgresql://user:password@host:5432/weather_db
```

3. **Export data from SQLite**
```python
import sqlite3
import pandas as pd

conn = sqlite3.connect('weather_data.db')
df = pd.read_sql_query("SELECT * FROM weather_data", conn)
df.to_csv('weather_data_export.csv', index=False)
conn.close()
```

4. **Import to PostgreSQL**
```bash
psql -U user -d weather_db -c "\COPY weather_data FROM 'weather_data_export.csv' WITH CSV HEADER;"
```

---

## Environment Variables for Production

```bash
# Flask
FLASK_ENV=production
SECRET_KEY=<generate-secure-key>
DEBUG=False

# Database
DATABASE_URL=postgresql://user:pass@prod-db.com:5432/weather
SQLALCHEMY_ECHO=False

# Security
ALLOWED_ORIGINS=https://yourdomain.com
CORS_ALLOW_CREDENTIALS=False
SESSION_COOKIE_SECURE=True
SESSION_COOKIE_HTTPONLY=True
SESSION_COOKIE_SAMESITE=Lax

# API Keys
OPENWEATHER_API_KEY=<production-key>

# Caching
CACHE_TYPE=redis
CACHE_REDIS_URL=redis://prod-cache.com:6379/1
CACHE_DEFAULT_TIMEOUT=600

# Logging
LOG_LEVEL=INFO
LOG_FILE=/var/log/weather-api/app.log
LOG_MAX_SIZE=10485760  # 10MB

# Monitoring
SENTRY_DSN=<your-sentry-url>
DATADOG_API_KEY=<your-datadog-key>

# Email
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=<gmail-address>
MAIL_PASSWORD=<app-password>
```

---

## Performance Optimization

### 1. Database Indexing
```sql
-- Create indexes for common queries
CREATE INDEX idx_location_city ON locations(city);
CREATE INDEX idx_weather_location_timestamp ON weather_data(location_id, timestamp);
CREATE INDEX idx_prediction_location_date ON temperature_predictions(location_id, prediction_date);
```

### 2. Caching Strategy
```python
# In backend/config.py
CACHE_TYPE = 'redis'
CACHE_REDIS_URL = 'redis://localhost:6379/0'
CACHE_DEFAULT_TIMEOUT = 600

# Cache current weather for 5 minutes
@cache.cached(timeout=300)
@app.route('/api/weather/current/<city>/<country>')
def get_current_weather(city, country):
    ...
```

### 3. Database Connection Pooling
```python
# In backend/config.py
SQLALCHEMY_ENGINE_OPTIONS = {
    'pool_size': 10,
    'pool_recycle': 3600,
    'pool_pre_ping': True,
}
```

### 4. Frontend Optimization
```bash
# Build optimized production bundle
npm run build

# Enable gzip compression
gzip on;
gzip_types text/plain text/css application/json application/javascript;
gzip_min_length 1024;
```

---

## Monitoring & Logging

### 1. Application Monitoring
```python
# Using Sentry
import sentry_sdk
from sentry_sdk.integrations.flask import FlaskIntegration

sentry_sdk.init(
    dsn="<your-sentry-url>",
    integrations=[FlaskIntegration()]
)
```

### 2. Log Aggregation
```yaml
# Docker Compose addition
services:
  loki:
    image: grafana/loki:latest
    ports:
      - "3100:3100"
  
  promtail:
    image: grafana/promtail:latest
    volumes:
      - /var/log:/var/log
```

### 3. Metrics & Alerts
```yaml
# Prometheus configuration
global:
  scrape_interval: 15s

scrape_configs:
  - job_name: 'weather-api'
    static_configs:
      - targets: ['localhost:9090']
```

---

## CI/CD Pipeline

### GitHub Actions Example
```yaml
name: Deploy to Production

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v2
      
      - name: Build Docker image
        run: docker build -t weather-api:${{ github.sha }} .
      
      - name: Push to registry
        run: docker push weather-api:${{ github.sha }}
      
      - name: Deploy to cloud
        run: |
          # Your deployment command
          gcloud run deploy weather-api \
            --image gcr.io/${{ secrets.GCP_PROJECT }}/weather-api:${{ github.sha }}
```

### GitLab CI Example
```yaml
stages:
  - build
  - test
  - deploy

build:
  stage: build
  script:
    - docker build -t weather-api .
    - docker push registry.gitlab.com/project/weather-api

deploy:
  stage: deploy
  script:
    - kubectl set image deployment/weather-api weather-api=registry.gitlab.com/project/weather-api:latest
```

---

## SSL/TLS Configuration

### Let's Encrypt with Nginx

```bash
# Install certbot
sudo apt-get install certbot python3-certbot-nginx

# Generate certificate
sudo certbot certonly --nginx -d yourdomain.com

# Auto-renew
sudo systemctl enable certbot.timer
sudo systemctl start certbot.timer
```

### Nginx SSL Configuration
```nginx
server {
    listen 443 ssl http2;
    server_name yourdomain.com;
    
    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;
    
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    ssl_prefer_server_ciphers on;
    
    # ... rest of configuration
}

# Redirect HTTP to HTTPS
server {
    listen 80;
    server_name yourdomain.com;
    return 301 https://$server_name$request_uri;
}
```

---

## Scaling Strategy

### Horizontal Scaling
```yaml
# Docker Compose with multiple instances
services:
  backend:
    build: ./backend
    deploy:
      replicas: 3  # Scale backend to 3 instances
    labels:
      - "traefik.enabled=true"
      - "traefik.http.routers.api.rule=Host(`api.example.com`)"
```

### Vertical Scaling
```bash
# Increase instance resources
# AWS: Change instance type from t3.micro to t3.small
# GCP: Increase machine type from n1-standard-1 to n1-standard-2
```

### Database Optimization
```sql
-- Partitioning by date for large tables
CREATE TABLE weather_data_2024 PARTITION OF weather_data
    FOR VALUES FROM ('2024-01-01') TO ('2025-01-01');
```

---

## Backup & Disaster Recovery

### Database Backups
```bash
# Daily automated backup
0 2 * * * pg_dump weather_db | gzip > /backups/weather_$(date +\%Y\%m\%d).sql.gz

# Restore from backup
gunzip < /backups/weather_20240221.sql.gz | psql weather_db
```

### Backup S3
```bash
# Upload to AWS S3
aws s3 cp weather_backup.sql.gz s3://weather-backups/$(date +\%Y\%m\%d)/

# Lifecycle policy: Archive after 30 days, delete after 90 days
```

---

## Troubleshooting

### High CPU Usage
1. Check slow queries: `EXPLAIN ANALYZE`
2. Optimize database indexes
3. Enable caching for frequently accessed data
4. Reduce prediction frequency

### High Memory Usage
1. Monitor model loading
2. Implement model garbage collection
3. Use smaller batch sizes
4. Enable memory optimization in PostgreSQL

### Database Connection Issues
```python
# Increase connection pool
SQLALCHEMY_ENGINE_OPTIONS = {
    'pool_size': 20,
    'max_overflow': 40,
    'pool_pre_ping': True,  # Test connections before use
}
```

### API Rate Limiting
```python
# Add rate limiting middleware
from flask_limiter import Limiter
limiter = Limiter(app, key_func=lambda: request.remote_addr)

@app.route('/api/weather/current/<city>/<country>')
@limiter.limit("60/minute")
def get_current_weather(city, country):
    ...
```

---

## Cost Optimization

- **AWS**: Use Reserved Instances (save 30-70%)
- **Database**: Use managed services (RDS) to reduce ops work
- **CDN**: CloudFront/Cloudflare for frontend caching
- **Monitoring**: Use lightweight tools like Grafana
- **Data**: Archive old weather data to cold storage

---

For more information, see [README.md](README.md) and [API_DOCS.md](API_DOCS.md)
