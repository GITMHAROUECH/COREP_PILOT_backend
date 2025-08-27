"""
Service d'exportation Excel/CSV pour COREP Tracker
Génère un fichier Excel avec le calendrier des tâches et la légende des équipes
"""

import pandas as pd
from datetime import datetime
import re
from io import BytesIO

# Mapping des équipes avec leurs intitulés et localisations
EQUIPES_MAPPING = {
    'NRM': {'intitule': 'Normes & Méthodes', 'localisation': 'FR'},
    'CONSO': {'intitule': 'Consolidation financière', 'localisation': 'FR'},
    'ACC-TN': {'intitule': 'Comptabilité', 'localisation': 'TN'},
    'RISQ': {'intitule': 'Risques (crédit/régul)', 'localisation': 'FR'},
    'MOA': {'intitule': 'Maîtrise d\'Ouvrage', 'localisation': 'FR'},
    'IT-SG': {'intitule': 'IT', 'localisation': 'SG'},
    'DQ': {'intitule': 'Data Quality / Contrôles', 'localisation': 'FR'},
    'GAR': {'intitule': 'Garanties / Collatéraux', 'localisation': 'FR'},
    'RPT': {'intitule': 'Reporting prudentiel (OneGate)', 'localisation': 'FR'},
    'CFO': {'intitule': 'Direction financière / Validation', 'localisation': 'FR'}
}

def map_responsable_to_equipe(responsable_text):
    """
    Mappe le texte du responsable vers un code équipe ACR
    """
    if not responsable_text:
        return 'MOA'  # Valeur par défaut
    
    responsable_lower = responsable_text.lower()
    
    # Mapping basé sur les mots-clés dans le texte du responsable
    if any(keyword in responsable_lower for keyword in ['norme', 'méthode', 'normes']):
        return 'NRM'
    elif any(keyword in responsable_lower for keyword in ['consolidation', 'conso', 'financière']):
        return 'CONSO'
    elif any(keyword in responsable_lower for keyword in ['comptabilité', 'comptable', 'acc']):
        return 'ACC-TN'
    elif any(keyword in responsable_lower for keyword in ['risque', 'crédit', 'régul', 'cro']):
        return 'RISQ'
    elif any(keyword in responsable_lower for keyword in ['it', 'regtech', 'technique', 'système']):
        return 'IT-SG'
    elif any(keyword in responsable_lower for keyword in ['data quality', 'contrôle', 'dq']):
        return 'DQ'
    elif any(keyword in responsable_lower for keyword in ['garantie', 'collatéral', 'gar']):
        return 'GAR'
    elif any(keyword in responsable_lower for keyword in ['reporting', 'prudentiel', 'onegate', 'rpt']):
        return 'RPT'
    elif any(keyword in responsable_lower for keyword in ['daf', 'direction financière', 'cfo', 'validation']):
        return 'CFO'
    elif any(keyword in responsable_lower for keyword in ['pmo', 'maîtrise', 'ouvrage', 'moa']):
        return 'MOA'
    else:
        return 'MOA'  # Valeur par défaut

def parse_date_jour(date_jour_str):
    """
    Parse la date/jour et retourne une date estimée
    """
    if not date_jour_str:
        return datetime(2025, 1, 1)
    
    # Si c'est déjà au format DD/MM
    if '/' in date_jour_str:
        try:
            day, month = date_jour_str.split('/')
            return datetime(2025, int(month), int(day))
        except:
            pass
    
    # Si c'est au format J+X
    if date_jour_str.startswith('J+') or date_jour_str.startswith('J-'):
        try:
            offset = int(date_jour_str[2:])
            base_date = datetime(2025, 1, 1)  # Date de référence
            from datetime import timedelta
            return base_date + timedelta(days=offset)
        except:
            pass
    
    # Valeur par défaut
    return datetime(2025, 1, 1)

def calculate_relative_workday(date_obj, base_date=None):
    """
    Calcule le jour ouvré relatif par rapport à une date de base
    """
    if base_date is None:
        base_date = datetime(2025, 1, 1)  # J0 = 1er janvier 2025
    
    delta = (date_obj - base_date).days
    
    # Approximation simple : 5 jours ouvrés par semaine
    # Cette logique peut être affinée selon vos besoins
    weeks = delta // 7
    remaining_days = delta % 7
    
    # Estimation des jours ouvrés (en excluant weekends)
    workdays = weeks * 5 + min(remaining_days, 5)
    
    return f"J+{workdays}" if workdays >= 0 else f"J{workdays}"

def export_calendar_to_excel(taches_data, phases_data):
    """
    Exporte le calendrier des tâches vers un fichier Excel
    
    Args:
        taches_data: Liste des tâches
        phases_data: Liste des phases
        
    Returns:
        BytesIO: Fichier Excel en mémoire
    """
    
    # Préparer les données pour la feuille principale
    calendar_data = []
    
    for tache in taches_data:
        # Mapper le responsable vers une équipe ACR
        equipe_acr = map_responsable_to_equipe(tache.get('responsable_R', ''))
        
        # Parser la date
        date_obj = parse_date_jour(tache.get('date_jour', ''))
        
        # Calculer le jour relatif ouvré
        d_relatif_ouvre = calculate_relative_workday(date_obj)
        
        # Formater la date
        date_formatted = date_obj.strftime('%d/%m/%Y')
        
        calendar_data.append({
            'TACHE': tache.get('nom_tache', ''),
            'EQUIPE_ACR': equipe_acr,
            'D_RELATIF_OUVRE': d_relatif_ouvre,
            'DATE': date_formatted,
            'STATUT': tache.get('statut', 'À faire')
        })
    
    # Créer le DataFrame principal et trier par date
    df_calendar = pd.DataFrame(calendar_data)
    df_calendar['DATE_SORT'] = pd.to_datetime(df_calendar['DATE'], format='%d/%m/%Y')
    df_calendar = df_calendar.sort_values('DATE_SORT')
    df_calendar = df_calendar.drop('DATE_SORT', axis=1)
    
    # Préparer les données pour la feuille légende
    legend_data = []
    for equipe_acr, info in EQUIPES_MAPPING.items():
        legend_data.append({
            'EQUIPE_ACR': equipe_acr,
            'EQUIPE_INTITULE': info['intitule'],
            'LOCALISATION': info['localisation']
        })
    
    df_legend = pd.DataFrame(legend_data)
    
    # Créer le fichier Excel en mémoire
    output = BytesIO()
    
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        # Feuille principale
        df_calendar.to_excel(writer, sheet_name='CALENDRIER', index=False)
        
        # Feuille légende
        df_legend.to_excel(writer, sheet_name='LEGENDE_EQUIPE', index=False)
        
        # Optionnel : Formatage des colonnes
        workbook = writer.book
        
        # Formatage de la feuille calendrier
        worksheet_calendar = writer.sheets['CALENDRIER']
        for column in worksheet_calendar.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            worksheet_calendar.column_dimensions[column_letter].width = adjusted_width
        
        # Formatage de la feuille légende
        worksheet_legend = writer.sheets['LEGENDE_EQUIPE']
        for column in worksheet_legend.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            worksheet_legend.column_dimensions[column_letter].width = adjusted_width
    
    output.seek(0)
    return output

def export_calendar_to_csv(taches_data, phases_data):
    """
    Exporte le calendrier des tâches vers un fichier CSV
    
    Args:
        taches_data: Liste des tâches
        phases_data: Liste des phases
        
    Returns:
        str: Contenu CSV
    """
    
    # Préparer les données
    calendar_data = []
    
    for tache in taches_data:
        # Mapper le responsable vers une équipe ACR
        equipe_acr = map_responsable_to_equipe(tache.get('responsable_R', ''))
        
        # Parser la date
        date_obj = parse_date_jour(tache.get('date_jour', ''))
        
        # Calculer le jour relatif ouvré
        d_relatif_ouvre = calculate_relative_workday(date_obj)
        
        # Formater la date
        date_formatted = date_obj.strftime('%d/%m/%Y')
        
        calendar_data.append({
            'TACHE': tache.get('nom_tache', ''),
            'EQUIPE_ACR': equipe_acr,
            'D_RELATIF_OUVRE': d_relatif_ouvre,
            'DATE': date_formatted,
            'STATUT': tache.get('statut', 'À faire')
        })
    
    # Créer le DataFrame et trier par date
    df_calendar = pd.DataFrame(calendar_data)
    df_calendar['DATE_SORT'] = pd.to_datetime(df_calendar['DATE'], format='%d/%m/%Y')
    df_calendar = df_calendar.sort_values('DATE_SORT')
    df_calendar = df_calendar.drop('DATE_SORT', axis=1)
    
    # Convertir en CSV
    return df_calendar.to_csv(index=False, sep=';', encoding='utf-8')

