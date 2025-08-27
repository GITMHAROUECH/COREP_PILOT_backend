from flask import Blueprint, jsonify, request
from src.models.corep import db, Phase, Tache, Risque

corep_bp = Blueprint('corep', __name__)

# Routes pour les phases
@corep_bp.route('/phases', methods=['GET'])
def get_phases():
    """Récupère toutes les phases"""
    phases = Phase.query.all()
    return jsonify([phase.to_dict() for phase in phases])

@corep_bp.route('/phases/<int:phase_id>', methods=['GET'])
def get_phase(phase_id):
    """Récupère une phase spécifique"""
    phase = Phase.query.get_or_404(phase_id)
    return jsonify(phase.to_dict())

# Routes pour les tâches
@corep_bp.route('/taches', methods=['GET'])
def get_taches():
    """Récupère toutes les tâches"""
    taches = Tache.query.all()
    return jsonify([tache.to_dict() for tache in taches])

@corep_bp.route('/taches/<int:tache_id>', methods=['GET'])
def get_tache(tache_id):
    """Récupère une tâche spécifique"""
    tache = Tache.query.get_or_404(tache_id)
    return jsonify(tache.to_dict())

@corep_bp.route('/taches/<int:tache_id>', methods=['PUT'])
def update_tache(tache_id):
    """Met à jour une tâche"""
    tache = Tache.query.get_or_404(tache_id)
    data = request.get_json()
    
    if 'statut' in data:
        tache.statut = data['statut']
    if 'notes' in data:
        tache.notes = data['notes']
    
    db.session.commit()
    return jsonify(tache.to_dict())

@corep_bp.route('/taches/phase/<int:phase_id>', methods=['GET'])
def get_taches_by_phase(phase_id):
    """Récupère toutes les tâches d'une phase"""
    taches = Tache.query.filter_by(id_phase=phase_id).all()
    return jsonify([tache.to_dict() for tache in taches])

# Routes pour les risques
@corep_bp.route('/risques', methods=['GET'])
def get_risques():
    """Récupère tous les risques"""
    risques = Risque.query.all()
    return jsonify([risque.to_dict() for risque in risques])

@corep_bp.route('/risques/<int:risque_id>', methods=['GET'])
def get_risque(risque_id):
    """Récupère un risque spécifique"""
    risque = Risque.query.get_or_404(risque_id)
    return jsonify(risque.to_dict())

# Route pour les statistiques du tableau de bord
@corep_bp.route('/dashboard/stats', methods=['GET'])
def get_dashboard_stats():
    """Récupère les statistiques pour le tableau de bord"""
    total_taches = Tache.query.count()
    completed_taches = Tache.query.filter_by(statut='Terminé').count()
    in_progress_taches = Tache.query.filter_by(statut='En cours').count()
    overdue_taches = Tache.query.filter_by(statut='En retard').count()
    pending_taches = Tache.query.filter_by(statut='À faire').count()
    
    # Statistiques par phase
    phases = Phase.query.all()
    phase_stats = []
    
    for phase in phases:
        phase_taches = Tache.query.filter_by(id_phase=phase.id).all()
        phase_completed = len([t for t in phase_taches if t.statut == 'Terminé'])
        phase_total = len(phase_taches)
        phase_progress = (phase_completed / phase_total * 100) if phase_total > 0 else 0
        
        phase_stats.append({
            'id': phase.id,
            'nom_phase': phase.nom_phase,
            'totalTasks': phase_total,
            'completedTasks': phase_completed,
            'progress': round(phase_progress, 1)
        })
    
    # Risques critiques
    risques = Risque.query.all()
    critical_risks = len([r for r in risques if 'blocage' in r.impact.lower() or 'retard' in r.impact.lower()])
    
    return jsonify({
        'totalTasks': total_taches,
        'completedTasks': completed_taches,
        'inProgressTasks': in_progress_taches,
        'overdueTasks': overdue_taches,
        'pendingTasks': pending_taches,
        'overallProgress': round((completed_taches / total_taches * 100) if total_taches > 0 else 0, 1),
        'phaseStats': phase_stats,
        'criticalRisks': critical_risks
    })

# Route pour l'export des données
@corep_bp.route('/export', methods=['GET'])
def export_data():
    """Exporte toutes les données"""
    phases = Phase.query.all()
    taches = Tache.query.all()
    risques = Risque.query.all()
    
    return jsonify({
        'phases': [phase.to_dict() for phase in phases],
        'taches': [tache.to_dict() for tache in taches],
        'risques': [risque.to_dict() for risque in risques],
        'exportDate': None  # Sera rempli côté frontend
    })

