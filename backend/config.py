import os
from datetime import timedelta

class Config:
    """Base configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-secret-key-change-in-production'
    
    # Database Configuration - supports both SQLite and PostgreSQL
    db_url = os.environ.get('DATABASE_URL')
    
    if db_url and db_url.startswith('postgresql://'):
        # PostgreSQL connection
        SQLALCHEMY_DATABASE_URI = db_url.replace('postgresql://', 'postgresql+psycopg2://')
    else:
        # SQLite fallback
        SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 'sqlite:///weather_data.db')
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_size': 10,
        'pool_recycle': 3600,
        'pool_pre_ping': True,
    }
    
    # API Configuration
    OPENWEATHER_API_KEY = os.environ.get('OPENWEATHER_API_KEY') or 'your_api_key_here'
    WEATHERAPI_KEY = os.environ.get('WEATHERAPI_KEY') or 'your_api_key_here'
    
    # CORS Configuration
    CORS_HEADERS = 'Content-Type'
    CORS_ORIGINS = ['http://localhost:3000', 'http://localhost:5000', '*']
    
    # Cache Configuration
    CACHE_TYPE = 'simple'
    CACHE_DEFAULT_TIMEOUT = 300
    
    # ML Configuration
    MODEL_PATH = 'ml_models/trained_models/'
    DATA_PATH = 'data/'
    
    # Prediction Config
    PREDICTION_DAYS = 7
    HISTORICAL_DAYS = 60

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False

class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
