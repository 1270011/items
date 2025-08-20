"""
Configuration settings for Startup Expense Tracker
"""

import os

class Config:
    """Base configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///expenses.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Application settings
    APP_NAME = "Startup Expense Tracker"
    APP_VERSION = "1.0.0"
    
    # Person names (customize these for your startup)
    PERSON_A_NAME = os.environ.get('PERSON_A_NAME', 'Person A')
    PERSON_B_NAME = os.environ.get('PERSON_B_NAME', 'Person B')
    
    # Default percentages
    DEFAULT_PERSON_A_PERCENT = 50.0
    DEFAULT_PERSON_B_PERCENT = 50.0
    
    # Currency settings
    CURRENCY_SYMBOL = "€"
    CURRENCY_CODE = "EUR"
    
    # Common tags for suggestions
    SUGGESTED_TAGS = [
        'furniture',
        'it',
        'subscription',
        'marketing',
        'legal',
        'travel',
        'utilities',
        'office',
        'software',
        'hardware',
        'services',
        'insurance'
    ]

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False
    
    # Use environment variables for production
    SECRET_KEY = os.environ.get('SECRET_KEY')
    if not SECRET_KEY:
        raise ValueError("SECRET_KEY environment variable is required for production")

class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}