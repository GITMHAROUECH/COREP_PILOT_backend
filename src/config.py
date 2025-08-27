"""
Configuration pour l'application COREP Tracker
Gestion des environnements de développement et de production
"""

import os
from urllib.parse import urlparse

class Config:
    """Configuration de base"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # Configuration CORS
    CORS_ORIGINS = os.environ.get('CORS_ORIGINS', '*').split(',')
    
    # Configuration de la base de données
    DATABASE_URL = os.environ.get('DATABASE_URL')
    
    if DATABASE_URL:
        # Parse de l'URL de base de données (pour PostgreSQL, MySQL, etc.)
        url = urlparse(DATABASE_URL)
        SQLALCHEMY_DATABASE_URI = DATABASE_URL
        
        # Correction pour PostgreSQL sur Heroku (postgresql:// -> postgresql+psycopg2://)
        if DATABASE_URL.startswith('postgres://'):
            SQLALCHEMY_DATABASE_URI = DATABASE_URL.replace('postgres://', 'postgresql+psycopg2://', 1)
    else:
        # Base de données SQLite par défaut pour le développement
        SQLALCHEMY_DATABASE_URI = 'sqlite:///database/app.db'
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Configuration Flask
    DEBUG = False
    TESTING = False
    
    # Configuration de l'application
    APP_NAME = 'COREP Tracker'
    APP_VERSION = '1.0.0'
    
    @staticmethod
    def init_app(app):
        pass

class DevelopmentConfig(Config):
    """Configuration pour le développement"""
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///database/app.db'

class ProductionConfig(Config):
    """Configuration pour la production"""
    DEBUG = False
    
    # En production, utiliser une base de données robuste
    if not Config.DATABASE_URL:
        # Si aucune DATABASE_URL n'est fournie, utiliser PostgreSQL par défaut
        SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
            'postgresql://user:password@localhost/corep_tracker'
    
    @staticmethod
    def init_app(app):
        Config.init_app(app)
        
        # Configuration spécifique à la production
        import logging
        from logging.handlers import RotatingFileHandler
        
        # Configuration des logs
        if not app.debug and not app.testing:
            if not os.path.exists('logs'):
                os.mkdir('logs')
            
            file_handler = RotatingFileHandler('logs/corep_tracker.log',
                                             maxBytes=10240, backupCount=10)
            file_handler.setFormatter(logging.Formatter(
                '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
            ))
            file_handler.setLevel(logging.INFO)
            app.logger.addHandler(file_handler)
            
            app.logger.setLevel(logging.INFO)
            app.logger.info('COREP Tracker startup')

class TestingConfig(Config):
    """Configuration pour les tests"""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False

# Dictionnaire des configurations
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}

def get_config():
    """Retourne la configuration basée sur la variable d'environnement"""
    return config[os.environ.get('FLASK_ENV', 'default')]

