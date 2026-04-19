# =============================================================================
# Honoris AI — Service Coach Soutenance
# Génère des plans de slides, scripts et conseils pour la soutenance de PFE
# =============================================================================

import logging
from app.models.schemas import PresentationResponse, Slide

logger = logging.getLogger(__name__)


class PresentationService:
    """
    Service de coaching pour la soutenance de PFE.
    Génère un plan de slides structuré, un script et des conseils.
    """

    def generate_presentation_plan(
        self,
        title: str,
        duration: str,
        field: str = None
    ) -> PresentationResponse:
        """
        Génère un plan de présentation complet.
        
        Args:
            title: Titre du PFE
            duration: Durée de soutenance (ex: '20 minutes')
            field: Filière (optionnel)
            
        Returns:
            PresentationResponse avec le plan complet
        """
        logger.info(f"Génération du plan de soutenance : '{title}' ({duration})")

        # Détermination du nombre de slides selon la durée
        duration_int = self._parse_duration(duration)
        num_slides = self._calculate_slides(duration_int)

        # Génération des slides
        slides = self._generate_slides(title, num_slides, field)

        # Génération du script
        speech_script = self._generate_speech_script(title, duration, field)

        # Conseils de posture
        posture_tips = self._generate_posture_tips()

        # Conseils généraux
        general_advice = self._generate_general_advice(duration_int)

        return PresentationResponse(
            title=title,
            total_slides=len(slides),
            slides=slides,
            speech_script=speech_script,
            posture_tips=posture_tips,
            general_advice=general_advice
        )

    def _parse_duration(self, duration: str) -> int:
        """Extrait la durée en minutes depuis une chaîne comme '20 minutes'."""
        import re
        numbers = re.findall(r'\d+', duration)
        if numbers:
            return int(numbers[0])
        return 20  # Par défaut 20 minutes

    def _calculate_slides(self, duration_minutes: int) -> int:
        """Calcule le nombre de slides optimal (1 slide ≈ 1-1.5 minute)."""
        if duration_minutes <= 15:
            return 10
        elif duration_minutes <= 20:
            return 12
        elif duration_minutes <= 30:
            return 15
        else:
            return 18

    def _generate_slides(self, title: str, num_slides: int, field: str = None) -> list:
        """Génère la liste des slides avec contenu et notes."""

        # Structure de base adaptée à 12 slides (la plus courante)
        slides_data = [
            {
                "title": "Page de Titre",
                "content": [
                    f"🎓 {title}",
                    "Projet de Fin d'Études",
                    "Université Centrale de Tunisie",
                    "[Votre Nom — Prénom]",
                    "[Filière — Promotion 20XX]",
                    "[Encadrant : Prof. Prénom NOM]"
                ],
                "notes": "Restez sur cette slide pendant votre introduction. Regardez le jury en face et souriez. "
                         "Commencez par vous présenter brièvement avant d'annoncer le titre."
            },
            {
                "title": "Plan de la Présentation",
                "content": [
                    "1. Contexte et Problématique",
                    "2. État de l'Art",
                    "3. Conception et Architecture",
                    "4. Réalisation — Démonstration",
                    "5. Tests et Résultats",
                    "6. Conclusion et Perspectives"
                ],
                "notes": "Annoncez le plan en 30 secondes maximum. Ce slide rassure le jury sur la structure de votre présentation."
            },
            {
                "title": "Contexte et Problématique",
                "content": [
                    "📌 Contexte général du domaine",
                    "❓ Problème identifié (avec un chiffre percutant)",
                    "🎯 Objectif principal de votre projet",
                    "✅ Périmètre de la solution proposée",
                    "⚡ Importance / Urgence du problème"
                ],
                "notes": "C'est la slide la plus importante. Expliquez POURQUOI ce projet est nécessaire. "
                         "Utilisez un chiffre ou une statistique pour ancrer la problématique dans la réalité."
            },
            {
                "title": "État de l'Art — Solutions Existantes",
                "content": [
                    "🔍 Panorama des solutions existantes",
                    "Solution A : ✅ Avantages / ❌ Limites",
                    "Solution B : ✅ Avantages / ❌ Limites",
                    "Solution C : ✅ Avantages / ❌ Limites",
                    "📊 Tableau comparatif (optionnel)",
                    "🏆 Positionnement de votre solution"
                ],
                "notes": "Montrez que vous connaissez ce qui existe. Le jury teste votre connaissance du domaine. "
                         "Un tableau comparatif est très efficace visuellement."
            },
            {
                "title": "Architecture de la Solution",
                "content": [
                    "🏗️ Schéma d'architecture global",
                    "• Couche Frontend : [Technologies]",
                    "• Couche Backend : [Technologies]",
                    "• Base de données : [Technologie]",
                    "• APIs / Services externes",
                    "🔧 Justification des choix technologiques"
                ],
                "notes": "Le diagramme d'architecture est clé. Expliquez POURQUOI vous avez choisi ces technologies. "
                         "Évitez le jargon sans explication."
            },
            {
                "title": "Conception — Modélisation",
                "content": [
                    "📐 Diagramme de classes principal",
                    "🔄 Diagramme de séquence (flux principal)",
                    "🗄️ Modèle de données (MCD simplifié)",
                    "📱 Wireframes des interfaces clés",
                    "✏️ Décisions de conception majeures"
                ],
                "notes": "Ne mettez pas tous vos diagrammes — choisissez les 2-3 plus parlants. "
                         "Expliquez chaque élément avant de passer au suivant."
            },
            {
                "title": "Réalisation — Démonstration Live",
                "content": [
                    "💻 Démonstration des fonctionnalités clés",
                    "• Fonctionnalité 1 : [Description]",
                    "• Fonctionnalité 2 : [Description]",
                    "• Fonctionnalité 3 : [Description]",
                    "🎬 Captures d'écran des interfaces",
                    "📱 Responsive / Multi-plateformes (si applicable)"
                ],
                "notes": "C'est le moment le plus attendu par le jury. Faites une DÉMONSTRATION LIVE si possible. "
                         "Si live impossible, utilisez des GIFs animés ou une vidéo courte."
            },
            {
                "title": "Fonctionnalités Avancées",
                "content": [
                    "⚙️ Fonctionnalités différenciantes",
                    "• [Feature avancée 1]",
                    "• [Feature avancée 2]",
                    "• [Module IA / Analytics / Sécurité]",
                    "🔐 Gestion de la sécurité",
                    "📊 Tableaux de bord / Rapports"
                ],
                "notes": "Mettez en avant ce qui rend votre projet unique. "
                         "Les fonctionnalités avancées comme l'IA, la sécurité ou les analytics impressionnent."
            },
            {
                "title": "Tests et Résultats",
                "content": [
                    "🧪 Stratégie de tests adoptée",
                    "✅ Tests unitaires : X tests / taux de couverture",
                    "🔗 Tests d'intégration : résultats",
                    "👥 Tests utilisateurs : retours qualitatifs",
                    "📈 Métriques de performance",
                    "🐛 Problèmes rencontrés et solutions"
                ],
                "notes": "Les chiffres parlent : taux de couverture de tests, temps de réponse, etc. "
                         "Mentionner les problèmes rencontrés et comment vous les avez résolus montre votre maturité."
            },
            {
                "title": "Difficultés et Leçons Apprises",
                "content": [
                    "⚠️ Principaux défis techniques rencontrés",
                    "• Défi 1 : [Description] → Solution adoptée",
                    "• Défi 2 : [Description] → Solution adoptée",
                    "📚 Compétences acquises pendant le projet",
                    "🔄 Ce que je ferais différemment",
                    "💡 Apport personnel et professionnel"
                ],
                "notes": "Cette slide montre votre recul critique. Le jury apprécie l'honnêteté et la réflexivité. "
                         "Ne présentez jamais un projet comme parfait."
            },
            {
                "title": "Conclusion et Perspectives",
                "content": [
                    "✅ Objectifs atteints vs. objectifs initiaux",
                    "📊 Bilan chiffré (fonctionnalités livrées, tests...)",
                    "🚀 Améliorations futures envisagées",
                    "• Court terme : [Amélioration 1]",
                    "• Long terme : [Amélioration 2]",
                    "🎯 Impact potentiel en production"
                ],
                "notes": "Terminez sur une note positive et ambitieuse. Montrez que votre projet a de l'avenir. "
                         "Le jury doit voir que vous avez une vision au-delà du stage."
            },
            {
                "title": "Merci — Questions & Réponses",
                "content": [
                    "🙏 Remerciements",
                    "• Université Centrale de Tunisie",
                    "• Encadrant académique : Prof. [NOM]",
                    "• Encadrant professionnel : [Nom] — [Entreprise]",
                    "• Famille et amis",
                    "",
                    "❓ Je suis prêt(e) à répondre à vos questions"
                ],
                "notes": "Attendez en silence après avoir dit 'Je vous remercie pour votre attention'. "
                         "Respirez avant de répondre aux questions. Dites 'C'est une excellente question' pour gagner du temps."
            },
        ]

        # Adaptation du nombre de slides
        if num_slides < len(slides_data):
            # Supprimer des slides non essentielles
            slides_to_remove = [7, 9]  # Fonctionnalités avancées et Difficultés
            slides_data = [s for i, s in enumerate(slides_data) if i not in slides_to_remove]

        return [
            Slide(
                number=i + 1,
                title=slide["title"],
                content=slide["content"],
                speaker_notes=slide["notes"]
            )
            for i, slide in enumerate(slides_data[:num_slides])
        ]

    def _generate_speech_script(self, title: str, duration: str, field: str = None) -> str:
        """Génère un script de discours pour l'introduction et les transitions."""
        return f"""# 📜 Script de Soutenance — {title}

## 🎬 Introduction (1-2 minutes)

"Bonjour à tous. Membres du jury, je vous remercie de l'attention que vous portez à ce travail.
Je m'appelle [Prénom Nom], étudiant(e) en [filière] à l'Université Centrale de Tunisie.
Aujourd'hui, j'ai l'honneur de vous présenter mon Projet de Fin d'Études intitulé :
**{title}**

Ce projet a été réalisé sous la direction de Monsieur/Madame [Nom de l'encadrant],
que je remercie chaleureusement pour ses précieux conseils tout au long de cette aventure."

---

## 🔑 Accroche — Slide Problématique

"Pour introduire mon sujet, permettez-moi de vous poser une question :
[Question percutante liée à votre problématique]

En effet, [chiffre ou statistique impactante]. C'est précisément ce problème que mon projet cherche à résoudre."

---

## 🔄 Transitions entre les parties

**Vers l'État de l'Art :**
"Avant de vous présenter ma solution, voyons ce qui existe déjà dans ce domaine..."

**Vers la Conception :**
"Fort de cette analyse, voici l'architecture que j'ai conçue pour répondre à cette problématique..."

**Vers la Démonstration :**
"Place maintenant à la partie la plus concrète : la démonstration de l'application..."

**Vers les Tests :**
"Une solution sans tests n'est pas fiable. Voici comment j'ai validé mon travail..."

**Vers la Conclusion :**
"Pour conclure, faisons le bilan de ce que nous avons accompli ensemble..."

---

## 🎤 Conclusion (1 minute)

"En résumé, ce projet m'a permis de [compétences acquises].
Les objectifs fixés ont été [atteints / partiellement atteints], notamment [exemple concret].

Les perspectives d'évolution sont prometteuses : à court terme, [amélioration 1] ;
à long terme, ce système pourrait [vision ambitieuse].

Je vous remercie pour votre attention et suis maintenant disponible pour répondre à vos questions."

---

## 💡 Gestion des Questions Difficiles

- **"Pourquoi ce choix technologique ?"**
  → "J'ai choisi [technologie] car [raison technique + raison pratique]. J'ai comparé avec [alternative] et..."

- **"Quelles sont les limites de votre solution ?"**
  → "Très bonne question. Je suis conscient(e) que [limite 1] et [limite 2]. En perspective, ces limites pourraient être adressées par..."

- **"Comment amélioreriez-vous ce projet ?"**
  → "Si je devais recommencer, j'adopterais [approche différente] pour [raison]. À l'avenir, j'envisage également..."
"""

    def _generate_posture_tips(self) -> list:
        """Génère des conseils de posture et de communication."""
        return [
            "**Positionnement :** Tenez-vous droit(e) et faites face au jury, pas à l'écran. Votre corps doit projeter la confiance.",
            "**Regard :** Établissez un contact visuel avec chaque membre du jury (2-3 secondes par personne). Évitez de fixer vos notes.",
            "**Voix :** Parlez lentement et articulez. En situation de stress, on a tendance à accélérer — respirez et ralentissez.",
            "**Mains :** Utilisez vos mains pour ponctuer votre discours mais évitez les gestes parasites (toucher le visage, croiser les bras).",
            "**Vêtements :** Habillez-vous de manière professionnelle et dans laquelle vous vous sentez bien. La tenue influence la confiance.",
            "**Nervosité :** C'est normal ! Prenez 3 respirations profondes avant d'entrer. Le stress est de l'énergie — canalisez-le.",
            "**Télécommande :** Utilisez un pointeur laser ou avancez les slides avec la télécommande — ne touchez pas à votre ordinateur pendant la présentation.",
            "**Timing :** Entraînez-vous avec un chronomètre. La ponctualité est un signe de respect pour le jury."
        ]

    def _generate_general_advice(self, duration_minutes: int) -> list:
        """Génère des conseils généraux adaptés à la durée."""
        slides_budget = self._calculate_slides(duration_minutes)
        time_per_slide = round(duration_minutes / slides_budget, 1)

        return [
            f"Avec {duration_minutes} minutes, prévoyez environ {slides_budget} slides et {time_per_slide} min par slide.",
            "Répétez votre soutenance au moins 5 fois à voix haute, chronomètre en main.",
            "Faites une répétition devant des proches (famille, amis) pour vous habituer au regard d'un public.",
            "Préparez votre ordinateur la veille et testez votre présentation sur l'ordinateur de la salle si possible.",
            "Arrivez 15 minutes avant pour installer votre matériel et vous familiariser avec l'espace.",
            "Prévoyez une version PDF de secours au cas où PowerPoint poserait des problèmes.",
            "Préparez 5 à 10 questions probables du jury avec vos réponses écrites à l'avance.",
            "La démonstration live impressionne toujours le jury — préparez un scénario de démonstration précis."
        ]


# Instance singleton
presentation_service = PresentationService()
