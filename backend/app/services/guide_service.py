# =============================================================================
# Honoris AI — Service de Génération de Guide de Projet
# Génère des plans de projet détaillés adaptés à la filière et méthodologie
# =============================================================================

import logging
from typing import List
from app.models.schemas import GuideResponse, WeeklyTask

logger = logging.getLogger(__name__)


# Templates de phases par méthodologie
METHODOLOGY_GUIDES = {

    "agile": {
        "4 mois": [
            WeeklyTask(
                week_or_phase="Sprint 0 (Semaines 1-2)",
                objective="Mise en place et cadrage",
                tasks=[
                    "Réunion de lancement avec l'encadrant",
                    "Définition du Product Backlog initial",
                    "Installation de l'environnement de développement",
                    "Étude bibliographique préliminaire",
                    "Rédaction du document de vision du produit"
                ],
                deliverable="Vision document + Backlog initial + Environnement configuré"
            ),
            WeeklyTask(
                week_or_phase="Sprint 1 (Semaines 3-4)",
                objective="Analyse et conception",
                tasks=[
                    "Recueil et analyse des besoins utilisateurs",
                    "Rédaction des User Stories priorisées",
                    "Modélisation de la base de données (MCD/MLD)",
                    "Wireframes des interfaces principales",
                    "Définition de l'architecture technique"
                ],
                deliverable="Cahier des charges + Diagrammes UML + Maquettes"
            ),
            WeeklyTask(
                week_or_phase="Sprint 2 (Semaines 5-6)",
                objective="Développement — Core features",
                tasks=[
                    "Développement des fonctionnalités prioritaires (MoSCoW Must-have)",
                    "Mise en place de la base de données",
                    "Développement de l'API backend",
                    "Tests unitaires des composants développés",
                    "Revue de sprint avec l'encadrant"
                ],
                deliverable="Version alpha de l'application (fonctionnalités de base)"
            ),
            WeeklyTask(
                week_or_phase="Sprint 3 (Semaines 7-8)",
                objective="Développement — Fonctionnalités secondaires",
                tasks=[
                    "Développement des fonctionnalités Should-have",
                    "Intégration frontend-backend",
                    "Tests d'intégration",
                    "Correction des bugs identifiés",
                    "Début de la rédaction du rapport"
                ],
                deliverable="Version beta de l'application + Chapitre 1 du rapport"
            ),
            WeeklyTask(
                week_or_phase="Sprint 4 (Semaines 9-10)",
                objective="Finalisation et tests",
                tasks=[
                    "Tests utilisateurs (UAT)",
                    "Optimisation des performances",
                    "Sécurisation de l'application",
                    "Documentation technique (API, déploiement)",
                    "Rédaction chapitres 2 et 3 du rapport"
                ],
                deliverable="Application complète + Documentation technique"
            ),
            WeeklyTask(
                week_or_phase="Phase Finale (Semaines 11-16)",
                objective="Rapport et soutenance",
                tasks=[
                    "Rédaction complète du rapport (chapitres 4 et 5)",
                    "Relecture et corrections avec l'encadrant",
                    "Préparation des slides de soutenance",
                    "Répétitions de la présentation",
                    "Dépôt du rapport et inscription à la soutenance"
                ],
                deliverable="Rapport final + Présentation PowerPoint"
            ),
        ],
        "6 mois": [
            WeeklyTask(
                week_or_phase="Sprint 0 (Semaines 1-2)",
                objective="Mise en place du projet",
                tasks=[
                    "Réunion de lancement et définition des objectifs",
                    "Recherche bibliographique approfondie",
                    "Installation de l'environnement de développement",
                    "Définition du Product Backlog complet"
                ],
                deliverable="Vision document + Backlog + Environnement"
            ),
            WeeklyTask(
                week_or_phase="Sprint 1 (Semaines 3-5)",
                objective="Analyse et spécifications",
                tasks=[
                    "Étude de l'existant et benchmarking",
                    "Recueil exhaustif des besoins",
                    "User Stories et critères d'acceptation",
                    "Architecture système et choix technologiques"
                ],
                deliverable="Document de spécifications fonctionnelles et techniques"
            ),
            WeeklyTask(
                week_or_phase="Sprint 2 (Semaines 6-9)",
                objective="Conception détaillée",
                tasks=[
                    "Modélisation UML complète (Use Case, Séquence, Classes)",
                    "Design de la base de données",
                    "Prototypage des interfaces (Figma)",
                    "Architecture des microservices/modules"
                ],
                deliverable="Dossier de conception + Prototypes"
            ),
            WeeklyTask(
                week_or_phase="Sprint 3 (Semaines 10-14)",
                objective="Développement principal",
                tasks=[
                    "Développement des fonctionnalités Must-have",
                    "Mise en place de l'API et de la base de données",
                    "Développement frontend",
                    "Tests unitaires continus (TDD recommandé)"
                ],
                deliverable="Version 1.0 de l'application"
            ),
            WeeklyTask(
                week_or_phase="Sprint 4 (Semaines 15-18)",
                objective="Fonctionnalités avancées",
                tasks=[
                    "Développement des fonctionnalités Should-have",
                    "Intégration de modules avancés",
                    "Tests d'intégration",
                    "Déploiement en environnement de staging"
                ],
                deliverable="Version 2.0 avec toutes les fonctionnalités"
            ),
            WeeklyTask(
                week_or_phase="Sprint 5 (Semaines 19-21)",
                objective="Tests et qualité",
                tasks=[
                    "Tests utilisateurs (UAT) avec retours",
                    "Correction des bugs",
                    "Optimisation des performances",
                    "Audit de sécurité"
                ],
                deliverable="Application stable et sécurisée"
            ),
            WeeklyTask(
                week_or_phase="Phase Finale (Semaines 22-26)",
                objective="Rapport et soutenance",
                tasks=[
                    "Rédaction complète du rapport",
                    "Relecture par l'encadrant",
                    "Préparation slides et script soutenance",
                    "Dépôt et soutenance"
                ],
                deliverable="Rapport final + Soutenance réussie"
            ),
        ]
    },

    "cycle en v": {
        "4 mois": [
            WeeklyTask(
                week_or_phase="Phase 1 — Expression des Besoins (Semaines 1-2)",
                objective="Analyse des besoins utilisateurs",
                tasks=[
                    "Entretiens avec les parties prenantes",
                    "Rédaction du cahier des charges",
                    "Définition du périmètre fonctionnel",
                    "Identification des contraintes"
                ],
                deliverable="Cahier des charges validé"
            ),
            WeeklyTask(
                week_or_phase="Phase 2 — Spécifications Fonctionnelles (Semaines 3-4)",
                objective="Spécification détaillée des fonctionnalités",
                tasks=[
                    "Diagrammes de cas d'utilisation",
                    "Description des processus métier",
                    "Maquettes et wireframes",
                    "Règles de gestion"
                ],
                deliverable="Dossier de spécifications fonctionnelles"
            ),
            WeeklyTask(
                week_or_phase="Phase 3 — Architecture Technique (Semaines 5-6)",
                objective="Conception architecturale",
                tasks=[
                    "Choix des technologies et justification",
                    "Architecture système (diagramme de déploiement)",
                    "Modélisation de la base de données",
                    "Plan de tests"
                ],
                deliverable="Dossier d'architecture technique"
            ),
            WeeklyTask(
                week_or_phase="Phase 4 — Conception Détaillée (Semaines 7-8)",
                objective="Conception fine des composants",
                tasks=[
                    "Diagrammes de classes",
                    "Diagrammes de séquence",
                    "Spécifications des interfaces",
                    "Préparation des cas de test unitaires"
                ],
                deliverable="Dossier de conception détaillée"
            ),
            WeeklyTask(
                week_or_phase="Phase 5 — Codage (Semaines 9-12)",
                objective="Développement et implémentation",
                tasks=[
                    "Développement des modules",
                    "Revues de code",
                    "Documentation du code",
                    "Tests unitaires"
                ],
                deliverable="Code source complet et documenté"
            ),
            WeeklyTask(
                week_or_phase="Phase 6 — Tests & Validation (Semaines 13-14)",
                objective="Tests et livraison",
                tasks=[
                    "Tests d'intégration",
                    "Tests de validation fonctionnelle",
                    "Correction des anomalies",
                    "Recette finale",
                    "Rédaction du rapport et soutenance"
                ],
                deliverable="Application validée + Rapport final"
            ),
        ]
    },

    "scrum": {
        "4 mois": [  # Référence au même template Agile
            WeeklyTask(
                week_or_phase="Sprint Planning (Semaine 1)",
                objective="Mise en place de l'équipe Scrum et du backlog",
                tasks=[
                    "Définition des rôles (Product Owner, Scrum Master)",
                    "Création du Product Backlog avec priorités",
                    "Définition de la Definition of Done (DoD)",
                    "Choix des outils (Jira, Trello, GitHub)"
                ],
                deliverable="Product Backlog priorisé + Outils configurés"
            ),
            WeeklyTask(
                week_or_phase="Sprint 1 — Fondations (Semaines 2-3)",
                objective="Réalisation des User Stories de haute priorité",
                tasks=[
                    "Daily Scrum (stand-up quotidien)",
                    "Développement des US prioritaires",
                    "Revue et rétrospective de sprint",
                    "Mise à jour du backlog"
                ],
                deliverable="Incrément logiciel livrable et testé"
            ),
            WeeklyTask(
                week_or_phase="Sprint 2 — Développement (Semaines 4-6)",
                objective="Fonctionnalités métier principales",
                tasks=[
                    "Développement des fonctionnalités cœur de métier",
                    "Tests d'acceptation",
                    "Intégration continue (CI/CD)",
                    "Sprint Review avec l'encadrant"
                ],
                deliverable="Version fonctionnelle de l'application"
            ),
            WeeklyTask(
                week_or_phase="Sprint 3 — Enrichissement (Semaines 7-9)",
                objective="Fonctionnalités secondaires et améliorations",
                tasks=[
                    "Développement des fonctionnalités complémentaires",
                    "Optimisation UX/UI",
                    "Tests de performance",
                    "Début de rédaction du rapport"
                ],
                deliverable="Application enrichie + Rapport partiel"
            ),
            WeeklyTask(
                week_or_phase="Sprint 4 — Finalisation (Semaines 10-12)",
                objective="Stabilisation et documentation",
                tasks=[
                    "Bug fixing et optimisation",
                    "Documentation utilisateur",
                    "Préparation du rapport final",
                    "Préparation de la soutenance"
                ],
                deliverable="Application finale + Rapport + Slides"
            ),
        ]
    }
}

GENERAL_TIPS = {
    "agile": [
        "Organisez des points hebdomadaires avec votre encadrant pour valider chaque sprint",
        "Utilisez un outil de gestion (Trello, Jira) pour visualiser votre backlog",
        "Documentez chaque sprint : décisions prises, problèmes rencontrés, solutions apportées",
        "Ne sautez pas les phases de tests — elles révèlent des problèmes majeurs tôt",
        "Gardez un journal de bord quotidien pour alimenter votre rapport facilement"
    ],
    "cycle en v": [
        "Validez chaque phase avec votre encadrant avant de passer à la suivante",
        "La phase de spécification est critique — ne la bâclez pas",
        "Préparez vos cas de test dès la phase de conception",
        "Documentez toutes les décisions de conception et leur justification",
        "La traçabilité entre besoins et code est essentielle dans le Cycle en V"
    ],
    "scrum": [
        "Maintenez un rythme régulier de sprints (2 semaines recommandé pour un PFE)",
        "La vélocité de l'équipe se construit sur les premiers sprints — soyez patients",
        "Chaque sprint doit produire un incrément potentiellement livrable",
        "La rétrospective est votre moment d'amélioration continue : prenez-la au sérieux",
        "Le Product Backlog doit rester vivant et être mis à jour régulièrement"
    ],
    "default": [
        "Commencez par un état de l'art solide : connaître l'existant est fondamental",
        "Définissez clairement la portée du projet dès le départ pour éviter le scope creep",
        "Communiquez régulièrement avec votre encadrant et n'attendez pas d'être bloqué",
        "Versionnez votre code avec Git dès le premier jour",
        "Rédigez votre rapport au fur et à mesure plutôt que tout à la fin"
    ]
}


class GuideService:
    """Service de génération de guides de projet personnalisés."""

    def generate_guide(
        self,
        title: str,
        field: str,
        duration: str,
        methodology: str
    ) -> GuideResponse:
        """
        Génère un guide de projet détaillé.
        
        Args:
            title: Titre du projet
            field: Filière académique
            duration: Durée du projet
            methodology: Méthodologie choisie
            
        Returns:
            GuideResponse avec le plan complet
        """
        logger.info(f"Génération de guide : '{title}' ({methodology}, {duration})")

        # Normalisation de la méthodologie
        methodology_key = methodology.lower().strip()

        # Récupération du template de phases
        if methodology_key in METHODOLOGY_GUIDES:
            method_phases = METHODOLOGY_GUIDES[methodology_key]
            # Récupérer la durée correspondante ou la première disponible
            duration_key = duration if duration in method_phases else list(method_phases.keys())[0]
            phases = method_phases[duration_key]
        else:
            # Utiliser Agile par défaut
            methodology_key = "agile"
            phases = METHODOLOGY_GUIDES["agile"].get("4 mois", [])

        # Conseils généraux
        tips_key = methodology_key if methodology_key in GENERAL_TIPS else "default"
        general_tips = GENERAL_TIPS[tips_key]

        return GuideResponse(
            title=title,
            methodology=methodology.capitalize(),
            total_duration=duration,
            phases=phases,
            general_tips=general_tips
        )


# Instance singleton
guide_service = GuideService()
