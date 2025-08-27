"""
Point d'entrée WSGI pour le déploiement en production
Utilisé par Gunicorn, uWSGI, et autres serveurs WSGI
"""

import os
import sys

# Ajouter le répertoire src au chemin Python
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.main_production import create_app

# Créer l'application pour la production
application = create_app('production')

if __name__ == "__main__":
    application.run()

