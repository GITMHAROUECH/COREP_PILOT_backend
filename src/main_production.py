"""
Point d'entrée principal pour l'application COREP Tracker en production
"""

import os
import sys
from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy

# Configuration du chemin
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

# Import de la configuration
from config import get_config

# Initialisation de l'extension SQLAlchemy
db = SQLAlchemy()

def create_app(config_name=None):
    """Factory pour créer l'application Flask"""
    app = Flask(__name__, static_folder=os.path.join(os.path.dirname(__file__), 'static'))
    
    # Configuration
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'production')
    
    config_class = get_config()
    app.config.from_object(config_class)
    
    # Initialisation des extensions
    db.init_app(app)
    
    # Configuration CORS
    CORS(app, origins=app.config.get('CORS_ORIGINS', ['*']))
    
    # Import des modèles
    from models.corep import Phase, Tache, Risque
    
    # Enregistrement des blueprints
    from routes.corep import corep_bp
    from routes.admin import admin_bp
    from routes.export import export_bp
    
    app.register_blueprint(corep_bp, url_prefix='/api')
    app.register_blueprint(admin_bp, url_prefix='/api/admin')
    app.register_blueprint(export_bp, url_prefix='/api/export')
    
    # Route de santé pour le monitoring
    @app.route('/health')
    def health_check():
        return jsonify({
            'status': 'healthy',
            'app': app.config.get('APP_NAME', 'COREP Tracker'),
            'version': app.config.get('APP_VERSION', '1.0.0'),
            'environment': config_name
        })
    
    # Route API racine
    @app.route('/api')
    def api_info():
        return jsonify({
            'message': 'COREP Tracker API',
            'version': app.config.get('APP_VERSION', '1.0.0'),
            'status': 'running',
            'endpoints': {
                'phases': '/api/phases',
                'taches': '/api/taches',
                'risques': '/api/risques',
                'dashboard': '/api/dashboard/stats',
                'admin': '/api/admin/',
                'export': '/api/export/'
            }
        })
    
    # Servir les fichiers statiques du frontend (pour déploiement full-stack)
    @app.route('/', defaults={'path': ''})
    @app.route('/<path:path>')
    def serve_frontend(path):
        """Servir les fichiers du frontend React"""
        static_folder_path = app.static_folder
        
        if static_folder_path is None:
            return jsonify({
                'message': 'COREP Tracker API',
                'version': app.config.get('APP_VERSION', '1.0.0'),
                'status': 'running - API only'
            })
        
        # Si le fichier existe, le servir
        if path != "" and os.path.exists(os.path.join(static_folder_path, path)):
            return send_from_directory(static_folder_path, path)
        
        # Sinon, servir index.html pour le routing côté client
        index_path = os.path.join(static_folder_path, 'index.html')
        if os.path.exists(index_path):
            return send_from_directory(static_folder_path, 'index.html')
        
        # Si pas de frontend, retourner les infos de l'API
        return jsonify({
            'message': 'COREP Tracker API',
            'version': app.config.get('APP_VERSION', '1.0.0'),
            'status': 'running - API only',
            'note': 'Frontend not deployed with this instance'
        })
    
    # Initialisation de la base de données
    with app.app_context():
        try:
            # Création des tables
            db.create_all()
            
            # Chargement des données initiales
            from data_loader import load_initial_data
            load_initial_data()
            
            app.logger.info('Base de données initialisée avec succès')
        except Exception as e:
            app.logger.error(f'Erreur lors de l\'initialisation de la base de données: {e}')
            raise
    
    return app

# Point d'entrée pour les serveurs WSGI (Gunicorn, uWSGI, etc.)
app = create_app('production')

# Point d'entrée pour le développement local
if __name__ == '__main__':
    # En développement, utiliser le serveur Flask intégré
    dev_app = create_app('development')
    port = int(os.environ.get('PORT', 5000))
    dev_app.run(host='0.0.0.0', port=port, debug=True)

