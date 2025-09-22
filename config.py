import os
from datetime import timedelta

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    API_BASE_URL = os.environ.get('API_BASE_URL', 'http://10.120.4.84:8000') #change to your backend url django's default is http://localhost:8000
    WS_BASE_URL = os.environ.get('WS_BASE_URL', 'http://10.120.4.84:8000/ws')
    
    # Session settings - ADD THIS LINE
    SESSION_TYPE = os.environ.get('SESSION_TYPE', 'filesystem')  # or 'redis', 'memcached', 'mongodb', 'sqlalchemy'
    
    PERMANENT_SESSION_LIFETIME = timedelta(hours=24)
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SECURE = False  # Set to True in production with HTTPS
    
    # Flask settings
    DEBUG = os.environ.get('FLASK_DEBUG', 'True') == 'True'
    TESTING = False

class ProductionConfig(Config):
    DEBUG = False
    SESSION_COOKIE_SECURE = True

class DevelopmentConfig(Config):
    DEBUG = True
    EXPLAIN_TEMPLATE_LOADING = False

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}