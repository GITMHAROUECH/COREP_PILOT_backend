"""
Routes d'exportation pour COREP Tracker
"""

from flask import Blueprint, jsonify, send_file
from datetime import datetime
from src.models.corep import Tache, Phase
from src.services.excel_export import export_calendar_to_excel, export_calendar_to_csv

export_bp = Blueprint('export', __name__)

@export_bp.route('/calendar/excel', methods=['GET'])
def export_calendar_excel():
    """
    Exporte le calendrier des tâches au format Excel
    """
    try:
        # Récupérer toutes les tâches et phases
        taches = Tache.query.all()
        phases = Phase.query.all()
        
        # Convertir en dictionnaires
        taches_data = [tache.to_dict() for tache in taches]
        phases_data = [phase.to_dict() for phase in phases]
        
        # Générer le fichier Excel
        excel_file = export_calendar_to_excel(taches_data, phases_data)
        
        # Nom du fichier avec timestamp
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'COREP_Calendrier_{timestamp}.xlsx'
        
        return send_file(
            excel_file,
            as_attachment=True,
            download_name=filename,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        )
        
    except Exception as e:
        return jsonify({'error': f'Erreur lors de l\'exportation Excel: {str(e)}'}), 500

@export_bp.route('/calendar/csv', methods=['GET'])
def export_calendar_csv():
    """
    Exporte le calendrier des tâches au format CSV
    """
    try:
        # Récupérer toutes les tâches et phases
        taches = Tache.query.all()
        phases = Phase.query.all()
        
        # Convertir en dictionnaires
        taches_data = [tache.to_dict() for tache in taches]
        phases_data = [phase.to_dict() for phase in phases]
        
        # Générer le contenu CSV
        csv_content = export_calendar_to_csv(taches_data, phases_data)
        
        # Nom du fichier avec timestamp
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'COREP_Calendrier_{timestamp}.csv'
        
        # Créer une réponse avec le contenu CSV
        from flask import Response
        return Response(
            csv_content,
            mimetype='text/csv',
            headers={'Content-Disposition': f'attachment; filename={filename}'}
        )
        
    except Exception as e:
        return jsonify({'error': f'Erreur lors de l\'exportation CSV: {str(e)}'}), 500

@export_bp.route('/teams/mapping', methods=['GET'])
def get_teams_mapping():
    """
    Retourne le mapping des équipes pour information
    """
    from src.services.excel_export import EQUIPES_MAPPING
    
    return jsonify({
        'equipes': EQUIPES_MAPPING,
        'description': 'Mapping des équipes utilisé pour l\'exportation'
    })

