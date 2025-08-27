from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Phase(db.Model):
    __tablename__ = 'phases'
    
    id = db.Column(db.Integer, primary_key=True)
    nom_phase = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    
    # Relation avec les tâches
    taches = db.relationship('Tache', backref='phase', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'nom_phase': self.nom_phase,
            'description': self.description
        }

class Tache(db.Model):
    __tablename__ = 'taches'
    
    id = db.Column(db.Integer, primary_key=True)
    id_phase = db.Column(db.Integer, db.ForeignKey('phases.id'), nullable=False)
    date_jour = db.Column(db.String(20), nullable=False)
    nom_tache = db.Column(db.String(500), nullable=False)
    interactions = db.Column(db.Text)
    responsable_R = db.Column(db.String(100))
    responsable_A = db.Column(db.String(100))
    responsable_C = db.Column(db.String(200))
    responsable_I = db.Column(db.String(200))
    livrables = db.Column(db.Text)
    statut = db.Column(db.String(50), default='À faire')
    notes = db.Column(db.Text)
    
    def to_dict(self):
        return {
            'id': self.id,
            'id_phase': self.id_phase,
            'date_jour': self.date_jour,
            'nom_tache': self.nom_tache,
            'interactions': self.interactions,
            'responsable_R': self.responsable_R,
            'responsable_A': self.responsable_A,
            'responsable_C': self.responsable_C,
            'responsable_I': self.responsable_I,
            'livrables': self.livrables,
            'statut': self.statut,
            'notes': self.notes
        }

class Risque(db.Model):
    __tablename__ = 'risques'
    
    id = db.Column(db.Integer, primary_key=True)
    reference = db.Column(db.String(20), nullable=False, unique=True)
    description_risque = db.Column(db.Text, nullable=False)
    impact = db.Column(db.Text, nullable=False)
    parade_mitigation = db.Column(db.Text, nullable=False)
    owner_risque = db.Column(db.String(100), nullable=False)
    
    def to_dict(self):
        return {
            'id': self.id,
            'reference': self.reference,
            'description_risque': self.description_risque,
            'impact': self.impact,
            'parade_mitigation': self.parade_mitigation,
            'owner_risque': self.owner_risque
        }

