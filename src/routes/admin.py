from flask import Blueprint, jsonify, request
from src.models.corep import db, Phase, Tache, Risque

admin_bp = Blueprint('admin', __name__)

# Routes d'administration pour les phases
@admin_bp.route('/phases', methods=['POST'])
def create_phase():
    """Créer une nouvelle phase"""
    data = request.get_json()
    
    if not data or 'nom_phase' not in data:
        return jsonify({'error': 'Le nom de la phase est requis'}), 400
    
    phase = Phase(
        nom_phase=data['nom_phase'],
        description=data.get('description', '')
    )
    
    db.session.add(phase)
    db.session.commit()
    
    return jsonify(phase.to_dict()), 201

@admin_bp.route('/phases/<int:phase_id>', methods=['PUT'])
def update_phase(phase_id):
    """Mettre à jour une phase"""
    phase = Phase.query.get_or_404(phase_id)
    data = request.get_json()
    
    if 'nom_phase' in data:
        phase.nom_phase = data['nom_phase']
    if 'description' in data:
        phase.description = data['description']
    
    db.session.commit()
    return jsonify(phase.to_dict())

@admin_bp.route('/phases/<int:phase_id>', methods=['DELETE'])
def delete_phase(phase_id):
    """Supprimer une phase"""
    phase = Phase.query.get_or_404(phase_id)
    
    # Vérifier s'il y a des tâches associées
    taches_count = Tache.query.filter_by(id_phase=phase_id).count()
    if taches_count > 0:
        return jsonify({'error': f'Impossible de supprimer la phase. {taches_count} tâche(s) y sont associées.'}), 400
    
    db.session.delete(phase)
    db.session.commit()
    
    return jsonify({'message': 'Phase supprimée avec succès'}), 200

# Routes d'administration pour les tâches
@admin_bp.route('/taches', methods=['POST'])
def create_tache():
    """Créer une nouvelle tâche"""
    data = request.get_json()
    
    required_fields = ['id_phase', 'date_jour', 'nom_tache']
    for field in required_fields:
        if not data or field not in data:
            return jsonify({'error': f'Le champ {field} est requis'}), 400
    
    # Vérifier que la phase existe
    phase = Phase.query.get(data['id_phase'])
    if not phase:
        return jsonify({'error': 'Phase non trouvée'}), 404
    
    tache = Tache(
        id_phase=data['id_phase'],
        date_jour=data['date_jour'],
        nom_tache=data['nom_tache'],
        interactions=data.get('interactions', ''),
        responsable_R=data.get('responsable_R', ''),
        responsable_A=data.get('responsable_A', ''),
        responsable_C=data.get('responsable_C', ''),
        responsable_I=data.get('responsable_I', ''),
        livrables=data.get('livrables', ''),
        statut=data.get('statut', 'À faire'),
        notes=data.get('notes', '')
    )
    
    db.session.add(tache)
    db.session.commit()
    
    return jsonify(tache.to_dict()), 201

@admin_bp.route('/taches/<int:tache_id>', methods=['DELETE'])
def delete_tache(tache_id):
    """Supprimer une tâche"""
    tache = Tache.query.get_or_404(tache_id)
    
    db.session.delete(tache)
    db.session.commit()
    
    return jsonify({'message': 'Tâche supprimée avec succès'}), 200

@admin_bp.route('/taches/<int:tache_id>/admin', methods=['PUT'])
def admin_update_tache(tache_id):
    """Mise à jour complète d'une tâche (administration)"""
    tache = Tache.query.get_or_404(tache_id)
    data = request.get_json()
    
    # Mise à jour de tous les champs possibles
    updatable_fields = [
        'id_phase', 'date_jour', 'nom_tache', 'interactions',
        'responsable_R', 'responsable_A', 'responsable_C', 'responsable_I',
        'livrables', 'statut', 'notes'
    ]
    
    for field in updatable_fields:
        if field in data:
            setattr(tache, field, data[field])
    
    # Vérifier que la phase existe si elle est modifiée
    if 'id_phase' in data:
        phase = Phase.query.get(data['id_phase'])
        if not phase:
            return jsonify({'error': 'Phase non trouvée'}), 404
    
    db.session.commit()
    return jsonify(tache.to_dict())

# Routes d'administration pour les risques
@admin_bp.route('/risques', methods=['POST'])
def create_risque():
    """Créer un nouveau risque"""
    data = request.get_json()
    
    required_fields = ['reference', 'description_risque', 'impact', 'parade_mitigation', 'owner_risque']
    for field in required_fields:
        if not data or field not in data:
            return jsonify({'error': f'Le champ {field} est requis'}), 400
    
    # Vérifier que la référence est unique
    existing_risque = Risque.query.filter_by(reference=data['reference']).first()
    if existing_risque:
        return jsonify({'error': 'Cette référence de risque existe déjà'}), 400
    
    risque = Risque(
        reference=data['reference'],
        description_risque=data['description_risque'],
        impact=data['impact'],
        parade_mitigation=data['parade_mitigation'],
        owner_risque=data['owner_risque']
    )
    
    db.session.add(risque)
    db.session.commit()
    
    return jsonify(risque.to_dict()), 201

@admin_bp.route('/risques/<int:risque_id>', methods=['PUT'])
def update_risque(risque_id):
    """Mettre à jour un risque"""
    risque = Risque.query.get_or_404(risque_id)
    data = request.get_json()
    
    updatable_fields = ['reference', 'description_risque', 'impact', 'parade_mitigation', 'owner_risque']
    
    # Vérifier l'unicité de la référence si elle est modifiée
    if 'reference' in data and data['reference'] != risque.reference:
        existing_risque = Risque.query.filter_by(reference=data['reference']).first()
        if existing_risque:
            return jsonify({'error': 'Cette référence de risque existe déjà'}), 400
    
    for field in updatable_fields:
        if field in data:
            setattr(risque, field, data[field])
    
    db.session.commit()
    return jsonify(risque.to_dict())

@admin_bp.route('/risques/<int:risque_id>', methods=['DELETE'])
def delete_risque(risque_id):
    """Supprimer un risque"""
    risque = Risque.query.get_or_404(risque_id)
    
    db.session.delete(risque)
    db.session.commit()
    
    return jsonify({'message': 'Risque supprimé avec succès'}), 200

# Routes utilitaires pour l'administration
@admin_bp.route('/reset-data', methods=['POST'])
def reset_data():
    """Réinitialiser toutes les données (ATTENTION: supprime tout!)"""
    try:
        # Supprimer toutes les données
        Tache.query.delete()
        Risque.query.delete()
        Phase.query.delete()
        
        # Recharger les données initiales
        from src.data_loader import load_initial_data
        load_initial_data()
        
        return jsonify({'message': 'Données réinitialisées avec succès'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Erreur lors de la réinitialisation: {str(e)}'}), 500

@admin_bp.route('/backup', methods=['GET'])
def backup_data():
    """Créer une sauvegarde de toutes les données"""
    phases = Phase.query.all()
    taches = Tache.query.all()
    risques = Risque.query.all()
    
    backup_data = {
        'phases': [phase.to_dict() for phase in phases],
        'taches': [tache.to_dict() for tache in taches],
        'risques': [risque.to_dict() for risque in risques],
        'backup_date': None  # Sera rempli côté frontend
    }
    
    return jsonify(backup_data)

@admin_bp.route('/import', methods=['POST'])
def import_data():
    """Importer des données depuis une sauvegarde"""
    data = request.get_json()
    
    if not data or 'phases' not in data or 'taches' not in data or 'risques' not in data:
        return jsonify({'error': 'Format de données invalide'}), 400
    
    try:
        # Supprimer les données existantes
        Tache.query.delete()
        Risque.query.delete()
        Phase.query.delete()
        
        # Importer les nouvelles données
        for phase_data in data['phases']:
            phase = Phase(**{k: v for k, v in phase_data.items() if k != 'id'})
            db.session.add(phase)
        
        db.session.flush()  # Pour obtenir les nouveaux IDs
        
        for tache_data in data['taches']:
            tache = Tache(**{k: v for k, v in tache_data.items() if k != 'id'})
            db.session.add(tache)
        
        for risque_data in data['risques']:
            risque = Risque(**{k: v for k, v in risque_data.items() if k != 'id'})
            db.session.add(risque)
        
        db.session.commit()
        
        return jsonify({'message': 'Données importées avec succès'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Erreur lors de l\'importation: {str(e)}'}), 500

