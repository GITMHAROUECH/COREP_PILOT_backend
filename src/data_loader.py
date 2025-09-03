"""
Script pour charger les données initiales dans la base de données
(Organisation banque FR : Compta SSC Tunis, IT Singapour, Conso Paris, Normes, DMO, Risques, MOA, Garanties, etc.)
"""
from src.models.corep import db, Phase, Tache, Risque

def load_initial_data():
    """Charge les données initiales du calendrier COREP"""

    # Vérifier si les données existent déjà
    if Phase.query.count() > 0:
        print("Les données existent déjà dans la base de données.")
        return

    # ----------------------
    # Phases
    # ----------------------
    phases_data = [
        {"id": 1, "nom_phase": "Pré-campagne (Déc. N-1) – Gouvernance & Readiness",
         "description": "Cadre de gouvernance, planning, habilitations, dry-runs, taxonomie"},
        {"id": 2, "nom_phase": "Phase 1 – Collecte & Préparation (J0→J5)",
         "description": "Kick-off, collectes différenciées (compta/risques/référentiels), contrôles de complétude"},
        {"id": 3, "nom_phase": "Phase 2 – Production & Contrôles N1 (J6→J12)",
         "description": "Reconstitutions, exécution moteurs RA, contrôles de cohérence, ratios v1"},
        {"id": 4, "nom_phase": "Phase 3 – Consolidation & Sign-offs (J13→J20)",
         "description": "Pré-production COREP/CA1, analyses de variation, validations internes"},
        {"id": 5, "nom_phase": "Phase 4 – Pré-dépôt & Contrôles EBA (J21→J30)",
         "description": "Validation rules EBA/ACPR, pré-dépôt, corrections, package final"},
        {"id": 6, "nom_phase": "Phase 5 – Dépôt & Clôture (J31→J40)",
         "description": "Dépôt officiel, communication interne, archivage, REX & plan d’amélioration"}
    ]

    # ----------------------
    # Tâches
    # ----------------------
    # NB: équipes utilisées (exemples réalistes) :
    # - Comptabilité (SSC Tunis) | Consolidation Groupe (Paris) | Normes & Réglementation (Paris)
    # - Data Management Office (DMO – Paris) | IT RegTech Ops (Singapour) | IT Sécurité (Accès/PRA)
    # - Risque Crédit – Expositions | Risque Crédit – Garanties & Collatéraux | Risque Marché | Risque Opérationnel
    # - Risque Modèles & Notation | PMO Réglementaire | Conformité | CIP | Audit Interne | ALM/Trésorerie | MOA Reporting
    taches_data = [
        # --------- Pré-campagne (Déc. N-1) ---------
        {"id": 1, "id_phase": 1, "date_jour": "01/12",
         "nom_tache": "Cadre de gouvernance (comités, rôles, RACI, SLA)",
         "interactions": "PMO Réglementaire; DAF; CRO; Consolidation Groupe (Paris); DMO; IT RegTech Ops (Singapour); Conformité; CIP",
         "responsable_R": "PMO Réglementaire", "responsable_A": "DAF",
         "responsable_C": "CRO, Conso, DMO, IT RegTech Ops, Conformité, CIP", "responsable_I": "Direction Générale",
         "livrables": "Note de gouvernance + RACI validés", "statut": "Terminé", "notes": ""},

        {"id": 2, "id_phase": 1, "date_jour": "05/12",
         "nom_tache": "Revue taxonomie EBA/ITS & impacts (scopes, mapping CA1)",
         "interactions": "Normes & Réglementation (Paris); Risque Modèles & Notation; Conformité; IT RegTech Ops",
         "responsable_R": "Normes & Réglementation (Paris)", "responsable_A": "DAF",
         "responsable_C": "Risque Modèles & Notation, Conformité, PMO", "responsable_I": "CRO",
         "livrables": "Note d’écarts + plan de prise en compte", "statut": "Terminé", "notes": ""},

        {"id": 3, "id_phase": 1, "date_jour": "10/12",
         "nom_tache": "Dry-run #1 – Collectes & DQ de base (compta/risques/référentiels)",
         "interactions": "Comptabilité (SSC Tunis); DMO; Risque Crédit – Expositions; IT RegTech Ops (Singapour)",
         "responsable_R": "IT RegTech Ops (Singapour)", "responsable_A": "CIO",
         "responsable_C": "DMO, Comptabilité (SSC Tunis), Risque Crédit – Expositions", "responsable_I": "PMO Réglementaire",
         "livrables": "Rapport dry-run #1 (complétude, manquants, délais)", "statut": "Terminé", "notes": ""},

        {"id": 4, "id_phase": 1, "date_jour": "15/12",
         "nom_tache": "Revue habilitations & PRA/BCP (RA/OneGate/ETL)",
         "interactions": "IT Sécurité (Accès/PRA); IT RegTech Ops (Singapour); PMO Réglementaire",
         "responsable_R": "IT Sécurité (Accès/PRA)", "responsable_A": "CIO",
         "responsable_C": "PMO, Risque Marché, Conformité", "responsable_I": "CRO",
         "livrables": "Checklist habilitations + PRA/BCP testés", "statut": "À faire", "notes": ""},

        {"id": 5, "id_phase": 1, "date_jour": "20/12",
         "nom_tache": "Dry-run #2 – Pré-CA1 & contrôles N1",
         "interactions": "Consolidation Groupe (Paris); Normes & Réglementation (Paris); Risque Crédit – Garanties",
         "responsable_R": "Consolidation Groupe (Paris)", "responsable_A": "DAF",
         "responsable_C": "Normes & Réglementation, Risque Crédit – Garanties, PMO", "responsable_I": "CRO",
         "livrables": "Brouillon CA1 + journal écarts", "statut": "À faire", "notes": ""},

        # --------- Phase 1 – Collectes différenciées (J0→J5) ---------
        {"id": 6, "id_phase": 2, "date_jour": "J+0",
         "nom_tache": "Kick-off arrêté prudentiel (jalons, risques, consignes DQ)",
         "interactions": "PMO Réglementaire; toutes équipes contributrices",
         "responsable_R": "PMO Réglementaire", "responsable_A": "DAF",
         "responsable_C": "CRO, Conso, DMO, IT RegTech Ops, Conformité", "responsable_I": "Direction Générale",
         "livrables": "Deck Kick-off + PV", "statut": "À faire", "notes": ""},

        # Collecte comptable (SSC Tunis)
        {"id": 7, "id_phase": 2, "date_jour": "J+1",
         "nom_tache": "Collecte comptable – balances GL et écritures d’inventaire",
         "interactions": "Comptabilité (SSC Tunis); Consolidation Groupe (Paris)",
         "responsable_R": "Comptabilité (SSC Tunis)", "responsable_A": "Responsable SSC Tunis",
         "responsable_C": "Consolidation Groupe (Paris)", "responsable_I": "PMO Réglementaire",
         "livrables": "Dumps GL versionnés", "statut": "À faire", "notes": ""},

        # Collectes risques (Crédit/Marché/OpRisk)
        {"id": 8, "id_phase": 2, "date_jour": "J+1",
         "nom_tache": "Collecte risques – expositions (corporate/retail/sovereign/institutions)",
         "interactions": "Risque Crédit – Expositions; IT RegTech Ops (Singapour)",
         "responsable_R": "Risque Crédit – Expositions", "responsable_A": "CRO",
         "responsable_C": "IT RegTech Ops, DMO", "responsable_I": "PMO Réglementaire",
         "livrables": "Fichiers expositions (EAD brutes)", "statut": "À faire", "notes": ""},

        {"id": 9, "id_phase": 2, "date_jour": "J+1",
         "nom_tache": "Collecte risques – garanties & collatéraux (haircuts/eligibility)",
         "interactions": "Risque Crédit – Garanties & Collatéraux; DMO",
         "responsable_R": "Risque Crédit – Garanties & Collatéraux", "responsable_A": "CRO",
         "responsable_C": "DMO, IT RegTech Ops", "responsable_I": "PMO Réglementaire",
         "livrables": "Fichiers garanties/collatéraux", "statut": "À faire", "notes": ""},

        {"id": 10, "id_phase": 2, "date_jour": "J+1",
         "nom_tache": "Collecte risques – marché (positions, dérivés, CVA)",
         "interactions": "Risque Marché; IT RegTech Ops (Singapour)",
         "responsable_R": "Risque Marché", "responsable_A": "CRO",
         "responsable_C": "IT RegTech Ops", "responsable_I": "PMO Réglementaire",
         "livrables": "Positions marché / sensibilités", "statut": "À faire", "notes": ""},

        {"id": 11, "id_phase": 2, "date_jour": "J+1",
         "nom_tache": "Collecte risques – opérationnel (événements pertes, indicateurs SMA)",
         "interactions": "Risque Opérationnel; DMO",
         "responsable_R": "Risque Opérationnel", "responsable_A": "CRO",
         "responsable_C": "DMO", "responsable_I": "PMO Réglementaire",
         "livrables": "Dataset pertes & indicateurs", "statut": "À faire", "notes": ""},

        # Collecte référentiels & paramètres
        {"id": 12, "id_phase": 2, "date_jour": "J+1",
         "nom_tache": "Collecte référentiels (contreparties, secteurs NACE, mapping CA1)",
         "interactions": "Data Management Office (DMO – Paris); Normes & Réglementation (Paris)",
         "responsable_R": "DMO – Paris", "responsable_A": "CIO",
         "responsable_C": "Normes & Réglementation, MOA Reporting", "responsable_I": "PMO Réglementaire",
         "livrables": "Jeux référentiels versionnés", "statut": "À faire", "notes": ""},

        {"id": 13, "id_phase": 2, "date_jour": "J+1",
         "nom_tache": "Collecte paramètres bâlois (PD/LGD/CCF, modèles IRB)",
         "interactions": "Risque Modèles & Notation; IT RegTech Ops",
         "responsable_R": "Risque Modèles & Notation", "responsable_A": "CRO",
         "responsable_C": "IT RegTech Ops, DMO", "responsable_I": "PMO Réglementaire",
         "livrables": "Paramètres bâlois (versions & périmètres)", "statut": "À faire", "notes": ""},

        # Contrôles de complétude / DQ distincts
        {"id": 14, "id_phase": 2, "date_jour": "J+2",
         "nom_tache": "DQ – complétude comptable (GL, écritures d’inventaire)",
         "interactions": "Comptabilité (SSC Tunis); Consolidation Groupe (Paris)",
         "responsable_R": "Comptabilité (SSC Tunis)", "responsable_A": "Responsable SSC Tunis",
         "responsable_C": "Consolidation Groupe", "responsable_I": "PMO Réglementaire",
         "livrables": "Journal manquants comptables", "statut": "À faire", "notes": ""},

        {"id": 15, "id_phase": 2, "date_jour": "J+2",
         "nom_tache": "DQ – complétude risques (expositions, garanties, marché, opRisk)",
         "interactions": "Risque Crédit – Expositions; Garanties; Marché; Opérationnel",
         "responsable_R": "Risque Crédit – Expositions", "responsable_A": "CRO",
         "responsable_C": "Garanties, Marché, Opérationnel, DMO", "responsable_I": "PMO Réglementaire",
         "livrables": "Journal manquants risques", "statut": "À faire", "notes": ""},

        {"id": 16, "id_phase": 2, "date_jour": "J+2",
         "nom_tache": "DQ – référentiels & mapping CA1",
         "interactions": "DMO – Paris; Normes & Réglementation",
         "responsable_R": "DMO – Paris", "responsable_A": "CIO",
         "responsable_C": "Normes & Réglementation, MOA Reporting", "responsable_I": "PMO Réglementaire",
         "livrables": "Journal référentiels (anomalies/mapping)", "statut": "À faire", "notes": ""},

        # Réconciliation initiale
        {"id": 17, "id_phase": 2, "date_jour": "J+3",
         "nom_tache": "Réconciliation compta/risques – passage #1 & corrections",
         "interactions": "Consolidation Groupe (Paris); Comptabilité SSC Tunis; Risque Crédit – Expositions; DMO",
         "responsable_R": "Consolidation Groupe (Paris)", "responsable_A": "DAF",
         "responsable_C": "Comptabilité (SSC Tunis), Risque Crédit – Expositions, DMO", "responsable_I": "PMO",
         "livrables": "Journal de réconciliation #1", "statut": "À faire", "notes": ""},

        # --------- Phase 2 – Production & contrôles N1 (J6→J12) ---------
        {"id": 18, "id_phase": 3, "date_jour": "J+6",
         "nom_tache": "Reconstitution compta/risques & retraitements contrôlés",
         "interactions": "Consolidation Groupe (Paris); Risque Crédit – Expositions",
         "responsable_R": "Consolidation Groupe (Paris)", "responsable_A": "DAF",
         "responsable_C": "Risque Crédit – Expositions, IT RegTech Ops", "responsable_I": "PMO",
         "livrables": "Journal des corrections (traçabilité)", "statut": "À faire", "notes": ""},

        {"id": 19, "id_phase": 3, "date_jour": "J+8",
         "nom_tache": "Exécution moteurs RA (Crédit/Marché/Opérationnel) + contrôles techniques",
         "interactions": "IT RegTech Ops (Singapour); Risque Crédit/Marché/OpRisk",
         "responsable_R": "IT RegTech Ops (Singapour)", "responsable_A": "CIO",
         "responsable_C": "Risque Crédit, Marché, OpRisk", "responsable_I": "Risque Modèles & Notation; Conso",
         "livrables": "Sorties RA + logs d’exécution", "statut": "À faire", "notes": ""},

        {"id": 20, "id_phase": 3, "date_jour": "J+10",
         "nom_tache": "Calcul des ratios (CET1, Tier 1, Total, coussins) – v1 + KPIs",
         "interactions": "Risque Modèles & Notation; Consolidation Groupe; PMO",
         "responsable_R": "Risque Modèles & Notation", "responsable_A": "CRO",
         "responsable_C": "Consolidation Groupe, PMO", "responsable_I": "DAF, ALM/Trésorerie",
         "livrables": "Note ratios v1 + KPIs", "statut": "À faire", "notes": ""},

        {"id": 21, "id_phase": 3, "date_jour": "J+12",
         "nom_tache": "Communication intermédiaire des ratios (v1) aux parties prenantes",
         "interactions": "PMO; DAF; CRO; ALM/Trésorerie; Conformité",
         "responsable_R": "PMO Réglementaire", "responsable_A": "DAF",
         "responsable_C": "CRO, ALM/Trésorerie, Conformité", "responsable_I": "Direction Générale",
         "livrables": "Note flash ratios v1", "statut": "À faire", "notes": ""},

        {"id": 22, "id_phase": 3, "date_jour": "J+12",
         "nom_tache": "Contrôles de cohérence N1 (tendances N/N-1, matérialité, alertes)",
         "interactions": "Risque Modèles & Notation; Conso; PMO; Conformité",
         "responsable_R": "Risque Modèles & Notation", "responsable_A": "CRO",
         "responsable_C": "Consolidation, PMO, Conformité", "responsable_I": "Direction Générale",
         "livrables": "Checklist N1 + plan d’actions", "statut": "À faire", "notes": ""},

        # --------- Phase 3 – Consolidation & sign-offs (J13→J20) ---------
        {"id": 23, "id_phase": 4, "date_jour": "J+13",
         "nom_tache": "Pré-production COREP (C01-C07, Leverage, Large Exposures, LCR/NSFR si périm.)",
         "interactions": "Risque Modèles & Notation; Consolidation; IT RegTech Ops",
         "responsable_R": "Risque Modèles & Notation", "responsable_A": "CRO",
         "responsable_C": "Consolidation Groupe, IT RegTech Ops", "responsable_I": "PMO",
         "livrables": "COREP v2 + contrôles structure", "statut": "À faire", "notes": ""},

        {"id": 24, "id_phase": 4, "date_jour": "J+15",
         "nom_tache": "Analyses de variation – par portefeuille (Crédit/Marché/OpRisk)",
         "interactions": "Risque Crédit; Marché; OpRisk; ALM/Trésorerie",
         "responsable_R": "Risque Crédit – Expositions", "responsable_A": "CRO",
         "responsable_C": "Marché, OpRisk, ALM/Trésorerie, Conso", "responsable_I": "PMO",
         "livrables": "Notes de variations (unitaires)", "statut": "À faire", "notes": ""},

        {"id": 25, "id_phase": 4, "date_jour": "J+16",
         "nom_tache": "Analyse de variation consolidée & messages clés",
         "interactions": "Risque Modèles & Notation; Consolidation; PMO; ALM/Trésorerie",
         "responsable_R": "Risque Modèles & Notation", "responsable_A": "CRO",
         "responsable_C": "Consolidation, PMO, ALM/Trésorerie", "responsable_I": "DAF, COMEX",
         "livrables": "Note d’analyse consolidée (drivers RWA/FP)", "statut": "À faire", "notes": ""},

        {"id": 26, "id_phase": 4, "date_jour": "J+18",
         "nom_tache": "Validations internes N2 (CRO/DAF) & arbitrages",
         "interactions": "CRO; DAF; PMO",
         "responsable_R": "CRO", "responsable_A": "CRO",
         "responsable_C": "DAF, PMO", "responsable_I": "Direction Générale",
         "livrables": "PV de sign-off N2", "statut": "À faire", "notes": ""},

        # --------- Phase 4 – Pré-dépôt & EBA (J21→J30) ---------
        {"id": 27, "id_phase": 5, "date_jour": "J+21",
         "nom_tache": "Validation Rules EBA/ACPR & correction rejets",
         "interactions": "Risque Modèles & Notation; IT RegTech Ops",
         "responsable_R": "Risque Modèles & Notation", "responsable_A": "CRO",
         "responsable_C": "IT RegTech Ops", "responsable_I": "PMO",
         "livrables": "Journal VR OK + rejets soldés", "statut": "À faire", "notes": ""},

        {"id": 28, "id_phase": 5, "date_jour": "J+24",
         "nom_tache": "Pré-dépôt technique (test) & contrôles de bout-en-bout",
         "interactions": "Risque Modèles & Notation; IT RegTech Ops (Singapour)",
         "responsable_R": "Risque Modèles & Notation", "responsable_A": "CRO",
         "responsable_C": "IT RegTech Ops", "responsable_I": "PMO",
         "livrables": "PV pré-dépôt + logs", "statut": "À faire", "notes": ""},

        {"id": 29, "id_phase": 5, "date_jour": "J+27",
         "nom_tache": "Package final (COREP signé, CA1, annexes, checklists)",
         "interactions": "Risque Modèles & Notation; Consolidation; PMO",
         "responsable_R": "Risque Modèles & Notation", "responsable_A": "CRO",
         "responsable_C": "Consolidation Groupe, PMO", "responsable_I": "DAF",
         "livrables": "Dossier final prêt dépôt", "statut": "À faire", "notes": ""},

        # --------- Phase 5 – Dépôt & Clôture (J31→J40) ---------
        {"id": 30, "id_phase": 6, "date_jour": "J+31",
         "nom_tache": "Dépôt officiel OneGate (ou portail national) + accusé réception",
         "interactions": "Risque Reporting; IT RegTech Ops",
         "responsable_R": "Risque Reporting", "responsable_A": "CRO",
         "responsable_C": "IT RegTech Ops", "responsable_I": "DAF, PMO",
         "livrables": "Accusé de dépôt + hash", "statut": "À faire", "notes": ""},

        {"id": 31, "id_phase": 6, "date_jour": "J+33",
         "nom_tache": "Communication interne des ratios & messages clés (COMEX/ALM)",
         "interactions": "PMO; ALM/Trésorerie; CRO; DAF",
         "responsable_R": "PMO Réglementaire", "responsable_A": "DAF",
         "responsable_C": "CRO, ALM/Trésorerie", "responsable_I": "Direction Générale",
         "livrables": "Note de communication + dashboard", "statut": "À faire", "notes": ""},

        {"id": 32, "id_phase": 6, "date_jour": "J+36",
         "nom_tache": "Archivage & traçabilité (XBRL, PDF, logs, datasets)",
         "interactions": "Risque Modèles & Notation; IT RegTech Ops; DMO",
         "responsable_R": "Risque Modèles & Notation", "responsable_A": "CRO",
         "responsable_C": "IT RegTech Ops, DMO", "responsable_I": "PMO",
         "livrables": "Dossier d’archive complet (audit-ready)", "statut": "À faire", "notes": ""},

        {"id": 33, "id_phase": 6, "date_jour": "J+39",
         "nom_tache": "REX & plan d’amélioration (quick wins, backlog)",
         "interactions": "PMO; CRO; DAF; DMO; IT RegTech Ops; Conformité; CIP; Audit Interne",
         "responsable_R": "PMO Réglementaire", "responsable_A": "DAF",
         "responsable_C": "CRO, DMO, IT RegTech Ops, Conformité, CIP, Audit", "responsable_I": "Direction Générale",
         "livrables": "Plan d’actions N+1 priorisé", "statut": "À faire", "notes": ""}
    ]

    # ----------------------
    # Risques (adaptés à l’organisation)
    # ----------------------
    risques_data = [
        {"id": 1, "reference": "R01",
         "description_risque": "Retard SSC Tunis (balances GL / écritures d’inventaire)",
         "impact": "Décalage J+5; réconciliations tardives; effet domino",
         "parade_mitigation": "SLA SSC; relances automatiques; back-up Paris; escalade DAF",
         "owner_risque": "Comptabilité (SSC Tunis)"},
        {"id": 2, "reference": "R02",
         "description_risque": "Incident batch/plateforme – IT RegTech Ops (Singapour)",
         "impact": "Impossibilité d’exécuter RA; glissement J+8/J+10",
         "parade_mitigation": "Monitoring; PRA; fenêtre de rattrapage; astreinte",
         "owner_risque": "IT RegTech Ops (Singapour)"},
        {"id": 3, "reference": "R03",
         "description_risque": "Qualité des données risques (expositions/garanties/marché/opRisk)",
         "impact": "RWA erronés; rejets; rework",
         "parade_mitigation": "Contrôles DQ dédiés; seuils; journal manquants; approbations métier",
         "owner_risque": "Directions de Risque (Crédit/Marché/OpRisk)"},
        {"id": 4, "reference": "R04",
         "description_risque": "Référentiels incomplets / mapping CA1 non aligné",
         "impact": "Incohérences COREP; refus VR",
         "parade_mitigation": "Gouvernance DMO; contrôles référentiels; revue Normes",
         "owner_risque": "Data Management Office (DMO – Paris)"},
        {"id": 5, "reference": "R05",
         "description_risque": "Évolutions EBA/ITS non prises en compte (taxonomie)",
         "impact": "Rejets validation rules; dépôts en retard",
         "parade_mitigation": "Veille mensuelle; dry-runs; checklists VR; pré-dépôt",
         "owner_risque": "Normes & Réglementation (Paris)"},
        {"id": 6, "reference": "R06",
         "description_risque": "Réconciliation compta/risques insuffisante ou tardive",
         "impact": "COREP/CA1 incohérents; risques d’audit",
         "parade_mitigation": "Passages J+3/J+6; seuils; double validation Conso/Risques",
         "owner_risque": "Consolidation Groupe (Paris)"},
        {"id": 7, "reference": "R07",
         "description_risque": "Erreurs CA1 / retraitements non tracés",
         "impact": "Ratios faux; exposition audit",
         "parade_mitigation": "4-eyes; journalisation; signatures N1/N2; MOA",
         "owner_risque": "Risque Modèles & Notation"},
        {"id": 8, "reference": "R08",
         "description_risque": "Habilitations / accès (RA, OneGate, référentiels) défaillants",
         "impact": "Blocage opérations; retard de dépôt",
         "parade_mitigation": "Revue D-15; tests d’accès; back-up owners; support étendu jours critiques",
         "owner_risque": "IT Sécurité (Accès/PRA)"},
        {"id": 9, "reference": "R09",
         "description_risque": "Défaut de communication des ratios et messages clés",
         "impact": "Décisions retardées; mauvaise information COMEX/ALM",
         "parade_mitigation": "Calendrier communication; note flash J+12; validation DAF/CRO",
         "owner_risque": "PMO Réglementaire"},
        {"id": 10, "reference": "R10",
         "description_risque": "Contrôles de second niveau (CIP/Conformité) non réalisés",
         "impact": "Points d’audit; remédiations coûteuses",
         "parade_mitigation": "Plan de contrôles; attestations CIP; suivi des écarts",
         "owner_risque": "Contrôle Interne Permanent (CIP)"},
    ]

    # ----------------------
    # Insertion
    # ----------------------
    for phase in phases_data:
        db.session.add(Phase(**phase))
    for tache in taches_data:
        db.session.add(Tache(**tache))
    for risque in risques_data:
        db.session.add(Risque(**risque))

    db.session.commit()
    print("Données initiales chargées avec succès!")
