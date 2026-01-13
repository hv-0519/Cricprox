"""
Application Configuration
=========================
"""

import os
from datetime import timedelta

class Config:
    '''Base configuration'''
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-prod'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'postgresql://cricprox:cricprox@localhost/cricprox_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Redis
    REDIS_URL = os.environ.get('REDIS_URL') or 'redis://localhost:6379/0'
    
    # JWT
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or SECRET_KEY
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)
    JWT_REFRESH_TOKEN_EXPIRES = timedelta(days=30)
    
    # SocketIO
    SOCKETIO_MESSAGE_QUEUE = REDIS_URL
    
    # ML Models
    ML_MODELS_PATH = 'app/ml/models/'
    
    # Feature Flags
    ENABLE_PREMIUM_FEATURES = True
    ENABLE_AI_HIGHLIGHTS = True
    
    # Performance
    LIVELINE_UPDATE_THRESHOLD_MS = 50
    MAX_CONCURRENT_MATCHES = 1000
    
    # Pagination
    ITEMS_PER_PAGE = 20

class DevelopmentConfig(Config):
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    DEBUG = False
    TESTING = False

class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'postgresql://cricprox:cricprox@localhost/cricprox_test'

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}