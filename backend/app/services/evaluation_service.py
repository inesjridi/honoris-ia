# =============================================================================
# Honoris AI — Service d'Évaluation de PFE
# Analyse et évalue les idées de PFE des étudiants
# =============================================================================

import logging
import random
from typing import List
from app.models.schemas import EvaluateResponse

logger = logging.getLogger(__name__)


# Bases de données de recommandations par filière
TECH_STACKS = {
    "informatique": {
        "web": ["React.js / Vue.js (Frontend)", "Node.js / Django / FastAPI (Backend)",
                "PostgreSQL / MongoDB (Base de données)", "Docker (Déploiement)", "Git (Versioning)"],
        "ia": ["Python 3.10+", "TensorFlow / PyTorch", "Scikit-learn", "Jupyter Notebook",
               "FastAPI (API REST)", "PostgreSQL"],
        "mobile": ["Flutter / React Native", "Firebase / Supabase (Backend)", "SQLite (local)", "Git"],
        "default": ["Python / Java / JavaScript", "Framework adapté au projet",
                    "Base de données relationnelle ou NoSQL", "Git pour le versioning", "Docker"]
    },
    "gestion": {
        "default": ["Microsoft Power BI (Tableaux de bord)", "Excel / Python (Analyse)",
                    "SAP / Oracle ERP (selon le contexte)", "SQL Server", "Power Automate"]
    },
    "finance": {
        "default": ["Python (Pandas, NumPy) pour l'analyse financière", "R Studio",
                    "Excel avancé", "Tableau / Power BI", "Bloomberg Terminal (si accès)"]
    },
    "default": {
        "default": ["Outils adaptés à la filière", "Logiciels de gestion de projet (Trello, Jira)",
                    "Suite Office", "Git pour le suivi des versions"]
    }
}

PLANNING_TEMPLATES = {
    "4 mois": [
        "Mois 1 : Étude bibliographique et cadrage du projet",
        "Mois 2 : Conception (architecture, modélisation, wireframes)",
        "Mois 3 : Réalisation et développement des fonctionnalités principales",
        "Mois 4 : Tests, corrections et rédaction du rapport final"
    ],
    "5 mois": [
        "Mois 1 : État de l'art et analyse des besoins",
        "Mois 2 : Conception détaillée et prototypage",
        "Mois 3 : Développement — Fonctionnalités core",
        "Mois 4 : Développement — Fonctionnalités avancées et intégration",
        "Mois 5 : Tests, optimisation, rapport et préparation soutenance"
    ],
    "6 mois": [
        "Mois 1 : Immersion, étude bibliographique et définition des objectifs",
        "Mois 2 : Analyse des besoins, spécifications et conception",
        "Mois 3 : Réalisation — Sprint 1 (fonctionnalités de base)",
        "Mois 4 : Réalisation — Sprint 2 (fonctionnalités avancées)",
        "Mois 5 : Tests unitaires, d'intégration et corrections",
        "Mois 6 : Rédaction du rapport, soutenance et remise finale"
    ],
    "default": [
        "Phase 1 : Analyse et étude bibliographique",
        "Phase 2 : Conception et architecture",
        "Phase 3 : Développement / Réalisation",
        "Phase 4 : Tests et validation",
        "Phase 5 : Rédaction et soutenance"
    ]
}

REFERENCES_BY_FIELD = {
    "informatique": [
        "Clean Code — Robert C. Martin (2008)",
        "Design Patterns — GoF (Gamma et al., 1994)",
        "The Pragmatic Programmer — Hunt & Thomas (1999)",
        "Revues IEEE Transactions on Software Engineering",
        "ACM Computing Surveys (digital.acm.org)"
    ],
    "ia": [
        "Deep Learning — Goodfellow, Bengio & Courville (2016)",
        "Pattern Recognition and Machine Learning — Bishop (2006)",
        "Revues Nature Machine Intelligence",
        "arXiv.org pour les prépublications en IA",
        "Proceedings NeurIPS, ICML, ICLR"
    ],
    "gestion": [
        "Management Information Systems — Laudon & Laudon",
        "Revues Harvard Business Review",
        "Journal of Management Information Systems",
        "Rapports McKinsey Global Institute",
        "Publications de l'AFNOR (normes de gestion)"
    ],
    "finance": [
        "Principles of Corporate Finance — Brealey, Myers & Allen",
        "Journal of Finance (JF)",
        "Review of Financial Studies (RFS)",
        "Publications de la Banque Centrale de Tunisie",
        "Rapports IASB (normes IFRS)"
    ],
    "default": [
        "Ouvrages spécialisés dans votre domaine",
        "Revues académiques indexées (Scopus, Web of Science)",
        "Thèses et mémoires sur Université Centrale et BDTH",
        "Publications de conférences internationales",
        "Rapports professionnels et études de cas"
    ]
}


class EvaluationService:
    """
    Service d'évaluation des idées de PFE.
    Analyse la pertinence, la faisabilité et la qualité académique des projets.
    """

    def evaluate_pfe_idea(
        self,
        title: str,
        field: str,
        description: str
    ) -> EvaluateResponse:
        """
        Évalue une idée de PFE selon 9 critères académiques.
        
        Args:
            title: Titre du projet
            field: Filière académique
            description: Description détaillée du projet
            
        Returns:
            EvaluateResponse avec l'évaluation complète
        """
        logger.info(f"Évaluation du projet : '{title}' (Filière: {field})")

        # Calcul du score basé sur des heuristiques
        score = self._calculate_score(title, field, description)

        # Analyse des forces et faiblesses
        strengths = self._identify_strengths(title, description, score)
        weaknesses = self._identify_weaknesses(title, description, score)

        # Analyse de faisabilité
        feasibility = self._assess_feasibility(description, field)

        # Suggestion d'amélioration
        improved_idea = self._suggest_improvement(title, field, description)

        # Stack technique recommandé
        tech_stack = self._recommend_tech_stack(field, description)

        # Planning proposé
        planning = PLANNING_TEMPLATES.get("4 mois")  # Par défaut 4 mois

        # Références bibliographiques
        field_lower = field.lower()
        refs_key = "informatique" if "info" in field_lower else \
                   "ia" if "ia" in field_lower or "intelligence" in field_lower else \
                   "gestion" if "gestion" in field_lower else \
                   "finance" if "finance" in field_lower else "default"
        references = REFERENCES_BY_FIELD.get(refs_key, REFERENCES_BY_FIELD["default"])

        # Conseils pour la soutenance
        defense_tips = self._generate_defense_tips(title, score)

        return EvaluateResponse(
            score=score,
            summary=self._generate_summary(title, score, field),
            strengths=strengths,
            weaknesses=weaknesses,
            feasibility=feasibility,
            improved_idea=improved_idea,
            tech_stack=tech_stack,
            planning=planning,
            references=references,
            defense_tips=defense_tips
        )

    def _calculate_score(self, title: str, field: str, description: str) -> int:
        """
        Calcule un score entre 0 et 10 basé sur plusieurs critères.
        Utilise des heuristiques sur la richesse du texte.
        """
        score = 5  # Score de base

        # Critère 1 : Longueur de la description (richesse du projet)
        desc_len = len(description)
        if desc_len > 300:
            score += 1
        if desc_len > 500:
            score += 1

        # Critère 2 : Présence de mots-clés de qualité académique
        quality_keywords = [
            "problématique", "analyse", "optimisation", "algorithme", "modèle",
            "données", "apprentissage", "automatique", "intelligence", "système",
            "plateforme", "intégration", "sécurité", "performance", "utilisateurs",
            "base de données", "api", "cloud", "microservices", "machine learning"
        ]
        keywords_found = sum(1 for kw in quality_keywords if kw in description.lower())
        score += min(2, keywords_found // 2)

        # Critère 3 : Titre bien formé
        if len(title) > 20 and len(title) < 100:
            score += 1

        # Limite le score entre 4 et 9
        return max(4, min(9, score))

    def _identify_strengths(
        self, title: str, description: str, score: int
    ) -> List[str]:
        """Identifie les points forts du projet."""
        strengths = []

        if score >= 7:
            strengths.append("Sujet pertinent et bien défini avec une problématique claire")
        if len(description) > 200:
            strengths.append("Description détaillée qui témoigne d'une bonne compréhension du domaine")
        if any(kw in description.lower() for kw in ["données", "analyse", "modèle", "apprentissage"]):
            strengths.append("Approche axée sur les données, très valorisée dans le marché actuel")
        if any(kw in description.lower() for kw in ["utilisateur", "ux", "interface", "expérience"]):
            strengths.append("Prise en compte de l'expérience utilisateur : approche centrée sur l'humain")
        if any(kw in description.lower() for kw in ["sécurité", "authentification", "cryptographie"]):
            strengths.append("Attention à la sécurité : composante critique et valorisante")
        if any(kw in description.lower() for kw in ["automatisation", "optimisation", "intelligence"]):
            strengths.append("Ambition d'automatisation ou d'optimisation : forte valeur ajoutée")

        # Assurer au moins 2 points forts
        if len(strengths) < 2:
            strengths.append("Sujet ancré dans les besoins réels du marché professionnel")
            strengths.append("Potentiel d'apprentissage technique significatif pour l'étudiant")

        return strengths[:4]  # Maximum 4 points forts

    def _identify_weaknesses(
        self, title: str, description: str, score: int
    ) -> List[str]:
        """Identifie les points faibles ou risques du projet."""
        weaknesses = []

        if len(description) < 100:
            weaknesses.append("Description trop succincte : il faut préciser la problématique et les objectifs")
        if score < 7:
            weaknesses.append("La portée du projet semble large : envisagez de la réduire pour être plus faisable")
        if "données" in description.lower() and "collecte" not in description.lower():
            weaknesses.append("La disponibilité des données n'est pas clairement mentionnée : vérifiez les sources")
        if not any(kw in description.lower() for kw in ["objectif", "but", "résoudre", "améliorer"]):
            weaknesses.append("La problématique n'est pas clairement articulée : définissez ce que vous résolvez")

        # Assurer au moins 2 points faibles
        if len(weaknesses) < 2:
            weaknesses.append("Risque de dérive de portée (scope creep) : définissez clairement le périmètre")
            weaknesses.append("Vérifiez la disponibilité et l'accessibilité des ressources nécessaires")

        return weaknesses[:4]

    def _assess_feasibility(self, description: str, field: str) -> str:
        """Évalue la faisabilité du projet."""
        complex_keywords = [
            "blockchain", "quantum", "réalité augmentée", "iot", "temps réel",
            "big data", "distribué", "edge computing"
        ]
        is_complex = any(kw in description.lower() for kw in complex_keywords)

        if is_complex:
            return (
                "⚠️ **Faisabilité Modérée** — Le projet intègre des technologies avancées qui nécessitent "
                "une expertise préalable. Recommandation : limitez le scope à un prototype fonctionnel "
                "et documentez bien les contraintes techniques. Prévoyez du temps pour la montée en compétence."
            )
        else:
            return (
                "✅ **Faisabilité Élevée** — Le projet semble techniquement réalisable dans le cadre d'un PFE "
                "standard de 4 à 6 mois. Assurez-vous d'avoir accès aux ressources (données, outils, serveurs) "
                "nécessaires dès le début du stage. Un découpage en sprints est recommandé."
            )

    def _suggest_improvement(self, title: str, field: str, description: str) -> str:
        """Génère une suggestion d'amélioration de l'idée."""
        return (
            f"Pour renforcer votre projet **'{title}'**, voici une piste d'amélioration :\n\n"
            "Envisagez d'ajouter une **dimension comparative** : après avoir développé votre solution, "
            "comparez ses performances avec au moins une solution existante ou un état de l'art. "
            "Cela apporte une valeur scientifique supplémentaire et démontre la maîtrise de votre domaine.\n\n"
            "De plus, intégrez un **tableau de bord d'analyse** pour visualiser les métriques clés "
            "de votre solution. Cela impressionne les jurys et rend le projet plus concret et mesurable."
        )

    def _recommend_tech_stack(self, field: str, description: str) -> List[str]:
        """Recommande un stack technique adapté."""
        field_lower = field.lower()

        if "info" in field_lower or "informatique" in field_lower:
            desc_lower = description.lower()
            if "mobile" in desc_lower:
                return TECH_STACKS["informatique"]["mobile"]
            elif any(kw in desc_lower for kw in ["ia", "intelligence", "apprentissage", "ml", "données"]):
                return TECH_STACKS["informatique"]["ia"]
            else:
                return TECH_STACKS["informatique"]["web"]
        elif "gestion" in field_lower:
            return TECH_STACKS["gestion"]["default"]
        elif "finance" in field_lower or "comptabilité" in field_lower:
            return TECH_STACKS["finance"]["default"]
        else:
            return TECH_STACKS["default"]["default"]

    def _generate_defense_tips(self, title: str, score: int) -> List[str]:
        """Génère des conseils de soutenance spécifiques au projet."""
        tips = [
            f"Ouvrez votre soutenance avec une démonstration live de votre projet — rien ne vaut le concret",
            "Préparez une slide 'Problématique' avec 1-2 chiffres percutants (ex: temps gagné, taux d'erreur réduit)",
            "Anticipez la question : 'Quelle est la valeur ajoutée par rapport à l'existant ?'",
            "Terminez par une slide 'Perspectives' : montrez que vous voyez plus loin que le projet actuel",
        ]
        if score < 7:
            tips.append("Soyez proactif sur les limites : les nommer vous-même montre votre esprit critique")
        return tips

    def _generate_summary(self, title: str, score: int, field: str) -> str:
        """Génère un résumé de l'évaluation."""
        appreciation = (
            "Excellent" if score >= 8 else
            "Très bon" if score >= 7 else
            "Bon" if score >= 6 else
            "Acceptable" if score >= 5 else "À améliorer"
        )
        return (
            f"**{appreciation} projet !** Votre idée de PFE en {field} obtient un score de **{score}/10**. "
            f"Ce projet présente un bon potentiel académique et professionnel. "
            f"Consultez les points détaillés ci-dessous pour maximiser vos chances de succès."
        )


# Instance singleton du service
evaluation_service = EvaluationService()
