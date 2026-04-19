# =============================================================================
# Honoris AI — Base de Connaissances
# Informations spécifiques à l'Université Centrale de Tunisie
# Utilisée comme première source de réponses avant d'appeler DialoGPT
# =============================================================================

from typing import Optional
import re


# =============================================================================
# BASE DE CONNAISSANCES PRINCIPALE
# Dictionnaire : question (en minuscules) → réponse formatée
# =============================================================================

KNOWLEDGE_BASE: dict[str, str] = {

    # --- Informations générales sur l'UC ---
    "qu'est-ce que l'université centrale": (
        "L'Université Centrale de Tunisie est un établissement privé d'enseignement supérieur "
        "membre du réseau Honoris United Universities — le premier groupe panafricain d'enseignement supérieur. "
        "Elle propose des formations de qualité dans les domaines de l'informatique, de la gestion, "
        "de l'ingénierie et des sciences humaines."
    ),
    "honoris united universities": (
        "Honoris United Universities est le premier réseau panafricain d'enseignement supérieur privé, "
        "présent dans plus de 10 pays africains avec plus de 30 institutions. "
        "L'Université Centrale de Tunisie en est un membre actif, bénéficiant d'une coopération "
        "internationale et de standards d'excellence académique reconnus."
    ),
    "filières disponibles": (
        "L'Université Centrale propose notamment les filières suivantes :\n"
        "• **Informatique & Systèmes d'Information** (Licence, Master, Ingénierie)\n"
        "• **Finance & Comptabilité**\n"
        "• **Management & Marketing**\n"
        "• **Génie Civil & Architecture**\n"
        "• **Sciences Juridiques**\n"
        "• **Communication & Médias**\n"
        "Pour la liste complète et à jour, consultez : universitecentrale.net"
    ),

    # --- Processus PFE ---
    "comment choisir mon sujet de pfe": (
        "Pour choisir un bon sujet de PFE, voici mes conseils en tant que Prof. Honoris :\n\n"
        "1. **Identifiez vos centres d'intérêt** dans votre domaine d'études\n"
        "2. **Consultez les sujets proposés** par les entreprises partenaires de l'UC\n"
        "3. **Définissez la problématique** : quel problème concret votre projet résout-il ?\n"
        "4. **Évaluez la faisabilité** sur la durée impartie (généralement 4 à 6 mois)\n"
        "5. **Rencontrez votre encadrant** pour valider l'idée avant de vous lancer\n\n"
        "💡 Utilisez l'outil **Évaluation de PFE** de cette plateforme pour obtenir un avis détaillé !"
    ),
    "quand ont lieu les soutenances": (
        "Les soutenances de PFE à l'Université Centrale ont généralement lieu :\n"
        "• **Session principale :** Juin (pour les étudiants ayant terminé leur stage en mai)\n"
        "• **Session de rattrapage :** Septembre\n\n"
        "Les dates précises sont communiquées par votre département en début de semestre. "
        "Consultez le portail étudiant de l'UC ou contactez votre administration."
    ),
    "date soutenance": (
        "Les soutenances de PFE se tiennent habituellement en **juin** (session principale) "
        "et en **septembre** (session de rattrapage). "
        "Rapprochez-vous de votre département pour les dates exactes de cette année académique."
    ),
    "comment rédiger mon rapport de pfe": (
        "La rédaction du rapport de PFE doit suivre une structure académique rigoureuse :\n\n"
        "**Structure recommandée :**\n"
        "1. Page de garde (Titre, Étudiant, Encadrant, Année)\n"
        "2. Remerciements\n"
        "3. Résumé (Français + Anglais)\n"
        "4. Table des matières\n"
        "5. Introduction générale\n"
        "6. Chapitre 1 : Contexte et Problématique\n"
        "7. Chapitre 2 : État de l'art / Étude bibliographique\n"
        "8. Chapitre 3 : Conception et Architecture\n"
        "9. Chapitre 4 : Réalisation et Tests\n"
        "10. Conclusion et Perspectives\n"
        "11. Bibliographie\n"
        "12. Annexes\n\n"
        "💡 Utilisez le **Générateur de Guide** de cette plateforme pour un planning détaillé !"
    ),
    "durée du stage pfe": (
        "La durée du stage PFE à l'Université Centrale est généralement de :\n"
        "• **4 mois** pour les licences et certaines formations de Bachelor\n"
        "• **5 à 6 mois** pour les masters et ingénieries\n\n"
        "Vérifiez les exigences spécifiques de votre programme auprès de votre département."
    ),
    "combien de pages pour le rapport": (
        "Le rapport de PFE doit généralement comporter :\n"
        "• **Licence/Bachelor :** 40 à 60 pages\n"
        "• **Master/Ingénierie :** 60 à 100 pages\n\n"
        "La qualité prime sur la quantité : un rapport bien structuré et bien argumenté "
        "est préférable à un rapport long mais creux."
    ),

    # --- Conseils de soutenance ---
    "comment préparer ma soutenance": (
        "Voici les étapes clés pour préparer une soutenance réussie :\n\n"
        "**Avant :**\n"
        "• Préparez 15 à 20 slides maximum, clairs et visuels\n"
        "• Répétez votre présentation à voix haute au moins 5 fois\n"
        "• Anticipez les questions du jury\n\n"
        "**Pendant :**\n"
        "• Commencez par une accroche forte (chiffre, problème, question)\n"
        "• Parlez lentement et clairement\n"
        "• Regardez le jury, pas l'écran\n"
        "• Gérez votre temps (respectez le timing)\n\n"
        "💡 Utilisez le **Coach Soutenance** de cette plateforme pour un plan de slides personnalisé !"
    ),
    "questions jury pfe": (
        "Les jurys de PFE posent souvent ces types de questions :\n\n"
        "• Pourquoi avez-vous choisi cette technologie ?\n"
        "• Quelles sont les limites de votre solution ?\n"
        "• Comment amélioreriez-vous ce projet ?\n"
        "• Quels problèmes avez-vous rencontrés et comment les avez-vous résolus ?\n"
        "• Comparez votre approche à d'autres solutions existantes\n"
        "• Quel est l'apport scientifique ou professionnel de votre travail ?\n\n"
        "Préparez des réponses claires et concises pour chacune de ces questions."
    ),

    # --- Méthodologies ---
    "qu'est-ce que la méthode agile": (
        "La méthode **Agile** est une approche itérative de gestion de projet qui favorise :\n"
        "• La livraison fréquente de fonctionnalités\n"
        "• La collaboration avec les parties prenantes\n"
        "• L'adaptation aux changements\n\n"
        "**Pour un PFE :** Divisez votre projet en **Sprints** de 2 semaines chacun, "
        "avec des objectifs clairs et des livrables à chaque fin de sprint.\n\n"
        "**SCRUM** est la framework Agile la plus utilisée en PFE informatique."
    ),
    "différence entre agile et cycle en v": (
        "**Cycle en V :** Approche séquentielle et rigide. Idéal pour des projets aux exigences fixes "
        "(systèmes embarqués, projets industriels). La phase de validation suit strictement la phase de conception.\n\n"
        "**Agile (SCRUM) :** Approche itérative et flexible. Idéal pour les projets web, "
        "les applications mobiles ou tout projet dont les besoins peuvent évoluer.\n\n"
        "**Conseil :** Pour la majorité des PFE informatiques, l'approche Agile est recommandée car "
        "elle permet de montrer une progression régulière à votre encadrant."
    ),

    # --- Technologies populaires ---
    "quelles technologies pour mon pfe informatique": (
        "Voici des stacks techniques populaires et bien vus dans les PFE informatiques :\n\n"
        "**Développement Web :**\n"
        "• Frontend : React.js, Vue.js, Angular\n"
        "• Backend : Node.js (Express), Django (Python), Spring Boot (Java)\n"
        "• Base de données : PostgreSQL, MongoDB, MySQL\n\n"
        "**Intelligence Artificielle / ML :**\n"
        "• Python + TensorFlow/PyTorch + Scikit-learn\n"
        "• Jupyter Notebook pour l'exploration des données\n\n"
        "**Mobile :**\n"
        "• Flutter (Dart) — multiplateforme iOS/Android\n"
        "• React Native\n\n"
        "**Conseil :** Choisissez des technologies que vous maîtrisez ou que vous pouvez apprendre rapidement."
    ),

    # --- Contacts et ressources ---
    "contact administration uc": (
        "Pour contacter l'administration de l'Université Centrale :\n"
        "• **Site web :** universitecentrale.net\n"
        "• **Adresse :** Tunis, Tunisie\n\n"
        "Pour toute question spécifique concernant votre PFE, "
        "adressez-vous directement à votre département académique ou à votre encadrant pédagogique."
    ),

    # --- Aide à la plateforme ---
    "que peux-tu faire": (
        "Je suis **Prof. Honoris**, votre superviseur académique IA ! Voici ce que je peux faire pour vous :\n\n"
        "🎓 **Chat IA :** Répondre à vos questions sur le PFE, les méthodologies, les technologies\n"
        "📊 **Évaluation :** Analyser votre idée de PFE et lui donner un score avec des recommandations\n"
        "📋 **Guide de Projet :** Générer un planning semaine par semaine adapté à votre projet\n"
        "🎤 **Coach Soutenance :** Préparer votre présentation avec un plan de slides et un script\n"
        "📚 **Bibliothèque :** Consulter des anciens PFE pour vous inspirer\n\n"
        "Comment puis-je vous aider aujourd'hui ?"
    ),
    "bonjour": (
        "Bonjour ! Je suis **Prof. Honoris**, votre superviseur académique IA de l'Université Centrale de Tunisie. "
        "Je suis là pour vous accompagner dans votre Projet de Fin d'Études (PFE).\n\n"
        "Que puis-je faire pour vous aujourd'hui ? Vous pouvez :\n"
        "• Me poser des questions sur votre PFE\n"
        "• Évaluer votre idée de projet\n"
        "• Générer un guide de projet\n"
        "• Préparer votre soutenance"
    ),
    "merci": (
        "Avec plaisir ! C'est ma mission de vous accompagner vers l'excellence académique. "
        "N'hésitez pas à me solliciter à nouveau si vous avez d'autres questions. "
        "Bonne continuation dans votre PFE ! 🎓"
    ),
    "évaluer mon projet": (
        "📊 **ÉVALUATION PROF. HONORIS**\n\n"
        "Je vais analyser ton projet selon 5 critères :\n\n"
        "1️⃣ Innovation (30%)\n"
        "2️⃣ Complexité technique (25%)\n"
        "3️⃣ Utilité réelle (20%)\n"
        "4️⃣ Impact (15%)\n"
        "5️⃣ Qualité académique (10%)\n\n"
        "💡 Envoie-moi ton idée pour obtenir un SCORE /100 + critique détaillée."
    ),

    "donne moi un score": (
        "📊 **MODE JURY ACTIVÉ**\n\n"
        "Envoie-moi :\n"
        "• ton idée de projet\n"
        "• technologies utilisées\n"
        "• problème résolu\n\n"
        "Je vais te donner :\n"
        "✔ Score /100\n"
        "✔ Points forts\n"
        "✔ Faiblesses\n"
        "✔ Niveau (débutant / bon / excellent / innovant)"
    ),

    # ---------------- INNOVATION ----------------
    "mon projet est-il innovant": (
        "🚀 **CHECK INNOVATION**\n\n"
        "Un projet est innovant si :\n"
        "✔ Résout un vrai problème\n"
        "✔ Utilise IA / API / automation\n"
        "✔ Apporte une amélioration réelle\n\n"
        "❌ Non innovant : simple CRUD ou copie d'un projet existant\n\n"
        "💡 Exemple innovant : AI Jury Simulator, Smart Coach, AI CV checker"
    ),

    # ---------------- PRESENTATION ----------------
    "comment faire une bonne présentation": (
        "🎤 **COACH PRESENTATION PFE**\n\n"
        "Structure idéale :\n"
        "1️⃣ Introduction + problème\n"
        "2️⃣ Objectifs\n"
        "3️⃣ Solution\n"
        "4️⃣ Architecture\n"
        "5️⃣ Démo\n"
        "6️⃣ Résultats\n"
        "7️⃣ Conclusion\n\n"
        "💡 Conseils jury :\n"
        "• parle lentement\n"
        "• regarde le jury\n"
        "• 10-15 slides max"
    ),

    "comment parler devant jury": (
        "🧠 **BODY LANGUAGE COACH**\n\n"
        "✔ posture droite\n"
        "✔ voix claire\n"
        "✔ contact visuel\n"
        "✔ ne pas lire les slides\n"
        "✔ respirer calmement\n\n"
        "💡 Le jury juge aussi la confiance, pas seulement le projet."
    ),

    # ---------------- SUPPORT ETUDIANTS ----------------
    "je ne sais pas coder": (
        "💡 Pas de souci !\n\n"
        "En PFE, tu n’as pas besoin d’être expert.\n\n"
        "✔ Tu peux utiliser des APIs\n"
        "✔ Tu peux intégrer des outils existants\n"
        "✔ L’important est la logique du projet\n\n"
        "Je peux t’aider à générer le code étape par étape."
    ),

    "comment commencer mon pfe": (
        "🚀 **GUIDE DÉBUT PFE**\n\n"
        "1️⃣ Choisir une idée simple mais utile\n"
        "2️⃣ Définir un problème clair\n"
        "3️⃣ Choisir technologies (Python + API conseillé)\n"
        "4️⃣ Faire un petit prototype\n"
        "5️⃣ Améliorer progressivement\n\n"
        "💡 Ne commence pas par le code → commence par l'idée."
    ),
     "comment choisir un bon sujet de pfe": (
        "Choisissez un sujet qui vous passionne, qui répond à un besoin réel (académique ou industriel) "
        "et qui est réalisable dans le temps imparti. Vérifiez la disponibilité des données et des outils. "
        "Discutez-en avec vos enseignants."
    ),

    "mon idée est-elle trop simple pour un pfe de master": (
        "Une idée simple mais bien exécutée vaut mieux qu'une idée complexe inachevée. "
        "L'important est la rigueur méthodologique, l'innovation (même incrémentale) et la qualité de la réalisation."
    ),

    "thématiques porteuses it santé business": (
        "En IT : IA générative, cybersécurité, edge computing. "
        "En Santé : télémédecine, IA diagnostique, dispositifs connectés. "
        "En Business : FinTech, durabilité, transformation digitale des PME."
    ),

    "comment formuler une bonne problématique": (
        "Partez d'un constat (problème observé), formulez une question précise et montrez la contribution de votre travail. "
        "Exemple : 'Comment améliorer la détection des maladies cardiaques via les capteurs grand public ?'"
    ),

    "changer sujet pfe": (
        "Oui, mais le plus tôt possible. Discutez avec votre encadrant pour vérifier la faisabilité dans le temps restant."
    ),

    "références bibliographiques pfe": (
        "Pour un PFE Master : 20 à 40 sources de qualité (articles scientifiques, livres, rapports techniques). "
        "La pertinence est plus importante que la quantité."
    ),

    "méthodologie projet pfe": (
        "Agile pour projets informatiques, Cycle en V pour systèmes stables, Design Thinking pour projets centrés utilisateur, "
        "Lean Startup pour projets entrepreneuriaux."
    ),

    "planning pfe 4 mois": (
        "Mois 1 : recherche + état de l’art. "
        "Mois 2 : conception. "
        "Mois 3 : développement. "
        "Mois 4 : tests + rédaction + soutenance."
    ),

    "technologies web pfe": (
        "Frontend : React / Vue. Backend : Node.js / Django / FastAPI. "
        "DB : PostgreSQL / MongoDB. Déploiement : Docker / VPS / Vercel."
    ),

    "sql ou nosql": (
        "SQL pour données structurées et relations. NoSQL pour données flexibles et évolutives."
    ),

    "tensorflow ou pytorch": (
        "PyTorch pour recherche et prototypage. TensorFlow pour production industrielle."
    ),

    "datasets pfe": (
        "Kaggle, UCI, Google Dataset Search, Data.gov.tn."
    ),

    "structure rapport pfe uc": (
        "Introduction, état de l’art, analyse besoins, conception, implémentation, tests, conclusion, bibliographie, annexes."
    ),

    "slides soutenance": (
        "10 à 12 slides maximum : contexte, problématique, solution, architecture, démo, résultats, conclusion."
    ),

    "questions jury": (
        "Pourquoi ce choix ? limites ? améliorations ? contribution ? validation ?"
    ),

    "relation encadrant": (
        "Réunion hebdomadaire recommandée. Envoyer un compte rendu après chaque échange."
    ),
    "salut": "Salut ! Prêt(e) à avancer sur votre projet ? Dites-moi où vous en êtes.",
    "bonjour": "Bonjour ! Comment puis-je vous aider avec votre PFE aujourd'hui ?",
    "bonsoir": "Bonsoir. Vous travaillez tard ? C'est bien de montrer de l'assiduité. Que puis-je faire pour vous ?",
    "au revoir": "Au revoir et bon courage pour la suite ! Revenez quand vous voulez.",
    "bye": "Bye ! N'hésitez pas si vous avez d'autres questions.",
    "merci": "Avec plaisir ! Bonne continuation pour votre PFE.",
    "merci beaucoup": "Tout le plaisir est pour moi. À bientôt !",

    "qui es-tu": (
        "Je suis Prof. Honoris, un assistant virtuel conçu pour vous guider dans votre PFE "
        "à l'Université Centrale de Tunisie. Je peux répondre à vos questions, évaluer vos idées "
        "et vous coacher pour la soutenance."
    ),

    # =============================================================================
    # 😟 DÉCOURAGEMENT & BLOCAGES
    # =============================================================================

    "je ne sais pas par où commencer": (
        "Commencez par lire des articles sur votre thème, puis formulez une question simple. "
        "Voulez-vous que je vous aide à découper votre sujet en étapes ?"
    ),

    "je suis bloqué": (
        "Ne vous inquiétez pas, c'est normal. Décrivez-moi votre problème et on va le résoudre ensemble."
    ),

    "je pense que je vais rater mon pfe": (
        "Non, vous n'allez pas rater. Un travail sérieux obtient toujours une note correcte. Continuez à avancer étape par étape."
    ),

    "je suis nul": (
        "Vous n'êtes pas nul. Le PFE est difficile pour tout le monde. Vous progressez déjà en travaillant dessus."
    ),

    "je n'ai pas le temps": (
        "Faites une liste de priorités. Même 30 minutes par jour suffisent pour avancer."
    ),

    "je suis fatigué": (
        "Reposez-vous. Le travail est plus efficace après une pause."
    ),

    "j'ai peur de la soutenance": (
        "C'est normal. La préparation est la clé. Répétez plusieurs fois et entraînez-vous à voix haute."
    ),

    "je veux abandonner": (
        "Ne baissez pas les bras. Vous êtes proche de la fin. On peut simplifier votre projet si besoin."
    ),

    # =============================================================================
    # ❓ AIDE GÉNÉRALE
    # =============================================================================

    "aide": "Dites-moi sur quoi vous avez besoin d'aide : sujet, rédaction, code, ou soutenance.",
    "peux-tu m'aider": "Oui bien sûr ! Expliquez-moi votre problème.",
    "j'ai une question": "Je vous écoute, quelle est votre question ?",
    "explique moi": "Dites-moi ce que vous ne comprenez pas et je vais simplifier.",
    "je ne comprends pas": "Reformulez et je vais vous expliquer plus simplement.",
    "qu'est ce qu'un pfe": (
        "Le PFE est un projet de fin d'études : un travail de recherche ou développement "
        "qui clôture votre cursus universitaire."
    ),

    # =============================================================================
    # 🎓 SOUTENANCE & JURY
    # =============================================================================

    "j'ai peur de la soutenance": "Préparez-vous bien et entraînez-vous. Vous allez réussir.",
    "questions jury": "Pourquoi ce choix ? limites ? améliorations ? contribution ? validation ?",
    "slides soutenance": "10 à 12 slides maximum avec introduction, solution, démo et conclusion.",

    # =============================================================================
    # 🤝 RELATION ENCADRANT
    # =============================================================================

    "encadrant ne répond pas": (
        "Relancez poliment par email. Sinon, passez à son bureau ou contactez le coordinateur."
    ),

    "encadrant": "Essayez de faire des points réguliers chaque semaine avec votre encadrant.",
    "donne moi des projets pour le hackaton": (
    "Voici des idées de projets innovants pour un hackathon :\n"
    "• Chatbot IA éducatif pour étudiants\n"
    "• Détection de fake news avec NLP\n"
    "• Application de santé connectée avec IA\n"
    "• Plateforme intelligente de recyclage (IoT + AI)\n"
    "• Assistant de productivité basé sur LLM\n"
    "• Système de recommandation de projets PFE\n"
    "• Application de traduction en temps réel (speech-to-text + NLP)\n"
),

"je veux faire un projet en ia par où commencer": (
    "Commencez par choisir un domaine : Computer Vision, NLP, Time Series ou Reinforcement Learning. "
    "Ensuite trouvez un dataset public et utilisez un modèle existant (ResNet, BERT, LSTM)."
),

"différence entre ai machine learning et deep learning": (
    "AI est le concept global. Machine Learning est une sous-partie qui apprend à partir des données. "
    "Deep Learning est une sous-partie du ML utilisant des réseaux de neurones profonds comme CNN et Transformers."
),
    "j'ai un problème avec la mise en page word tout se décale": (
    "Utilisez les styles (Titre 1, Titre 2, Normal) plutôt que de modifier manuellement la police. "
    "Activez les marques de paragraphe (¶) pour voir les sauts cachés. "
    "Utilisez des sauts de section pour gérer les pages."
),

"comment numéroter les pages à partir de l'introduction": (
    "Insérez un saut de section entre sommaire et introduction. "
    "Désactivez 'Lier au précédent' dans l'en-tête. "
    "Puis démarrez la numérotation à partir de 1."
),


# =============================================================================
# 🎨 DESIGN UI / SLIDES
# =============================================================================

"quelles couleurs pour mes slides": (
    "Utilisez Rouge UC #C41230 et Bleu foncé #1A2744. "
    "Limitez à 3 couleurs maximum pour garder un design propre."
),


"quelle taille de police pour soutenance": (
    "Titre: 32-36pt, texte: 18-24pt minimum. "
    "Ne descendez jamais sous 16pt."
),

# =============================================================================
# 🧩 UML / ARCHITECTURE
# =============================================================================

"je dois faire un diagramme uml mais je suis perdu": (
    "Commencez par cas d'utilisation, puis diagramme de classes. "
    "Utilisez Draw.io ou PlantUML."
),


# =============================================================================
# 🚫 PLAGIAT
# =============================================================================

"qu'est-ce qui est considéré comme du plagiat": (
    "Copier sans citer, paraphraser sans référence ou utiliser du code sans mention."
),

"j'ai utilisé chatgpt est-ce du plagiat": (
    "Non si vous reformulez et comprenez. Mentionnez l'utilisation dans le rapport."
),

"mon taux de plagiat est élevé": (
    "Visez moins de 20%. Reformulez et ajoutez des citations."
),

# =============================================================================
# 🛠️ DEBUG / DEV
# =============================================================================

"mon code ne fonctionne plus après mise à jour": (
    "Utilisez un environnement virtuel et fixez les versions dans requirements.txt."
),

"erreur cors policy": (
    "Activez CORS middleware dans votre backend et autorisez le frontend."
),

"mon site n'est pas responsive": (
    "Utilisez flexbox, grid et media queries."
),

# =============================================================================
# ⏳ TEMPS / STRESS
# =============================================================================

"je suis en retard sur mon pfe": (
    "Réduisez le périmètre et concentrez-vous sur le MVP."
),

"je passe trop de temps sur un détail": (
    "Appliquez la règle 80/20 et avancez sur les tâches principales."
),

"dernière semaine avant rendu": (
    "Ne codez plus. Concentrez-vous sur rapport, bugs critiques et démo."
),
}

# =============================================================================
# MOTS-CLÉS POUR LA CORRESPONDANCE FLOUE
# Associe des mots-clés courants à des clés de la base de connaissances
# =============================================================================

KEYWORD_MAPPING: dict[str, str] = {
    "soutenance": "comment préparer ma soutenance",
    "jury": "questions jury pfe",
    "sujets pfe": "comment choisir mon sujet de pfe",
    "choisir sujet": "comment choisir mon sujet de pfe",
    "rapport": "comment rédiger mon rapport de pfe",
    "rédaction": "comment rédiger mon rapport de pfe",
    "pages rapport": "combien de pages pour le rapport",
    "durée stage": "durée du stage pfe",
    "agile": "qu'est-ce que la méthode agile",
    "scrum": "qu'est-ce que la méthode agile",
    "technologies": "quelles technologies pour mon pfe informatique",
    "stack": "quelles technologies pour mon pfe informatique",
    "react": "quelles technologies pour mon pfe informatique",
    "filières": "filières disponibles",
    "honoris": "honoris united universities",
    "université centrale": "qu'est-ce que l'université centrale",
    "contact": "contact administration uc",
    "aide": "que peux-tu faire",
    "bonjour": "bonjour",
    "merci": "merci",
    "quand": "quand ont lieu les soutenances",
    "score": "donne moi un score",
    "évaluation": "évaluer mon projet",
    "evaluer": "évaluer mon projet",
    "jury": "donne moi un score",
    "innovation": "mon projet est-il innovant",
    "innovant": "mon projet est-il innovant",
    "presentation": "comment faire une bonne présentation",
    "soutenance": "comment parler devant jury",
    "body language": "comment parler devant jury",
    "je sais pas coder": "je ne sais pas coder",
    "débuter pfe": "comment commencer mon pfe",
    "commencer pfe": "comment commencer mon pfe",
     # --- PFE général ---
    "sujet pfe": "comment choisir un bon sujet de pfe",
    "choisir sujet": "comment choisir un bon sujet de pfe",
    "idée pfe": "mon idée est-elle trop simple pour un pfe de master",
    "problématique": "comment formuler une bonne problématique",
    "changer sujet": "changer sujet pfe",
    "références": "références bibliographiques pfe",
    "bibliographie": "références bibliographiques pfe",

    # --- Méthodologie ---
    "méthode": "méthodologie projet pfe",
    "agile": "méthodologie projet pfe",
    "scrum": "méthodologie projet pfe",
    "planning": "planning pfe 4 mois",
    "organisation": "planning pfe 4 mois",

    # --- Technologies ---
    "web": "technologies web pfe",
    "react": "technologies web pfe",
    "backend": "technologies web pfe",
    "frontend": "technologies web pfe",

    "sql": "sql ou nosql",
    "database": "sql ou nosql",
    "base de données": "sql ou nosql",

    "dataset": "datasets pfe",
    "données": "datasets pfe",

    # --- Rapport ---
    "rapport": "structure rapport pfe uc",
    "mémoire": "structure rapport pfe uc",
    "chapitre": "structure rapport pfe uc",
    "structure": "structure rapport pfe uc",

    # --- Soutenance ---
    "slides": "slides soutenance",
    "presentation": "slides soutenance",
    "soutenance": "slides soutenance",
    "jury": "questions jury pfe",

    # --- Encadrant ---
    "encadrant": "relation encadrant",
    "prof": "relation encadrant",
    "suivi": "relation encadrant",
    "salut": "salut",
    "bonjour": "bonjour",
    "bonsoir": "bonsoir",
    "bye": "bye",
    "au revoir": "au revoir",
    "merci": "merci",
    "merci beaucoup": "merci beaucoup",

    # --- Identité ---
    "qui es tu": "qui es-tu",
    "qui es-tu": "qui es-tu",

    # --- Blocages ---
    "bloqué": "je suis bloqué",
    "je bloque": "je suis bloqué",
    "je sais pas commencer": "je ne sais pas par où commencer",
    "je suis perdu": "je ne sais pas par où commencer",
    "je vais rater": "je pense que je vais rater mon pfe",
    "je suis nul": "je suis nul",
    "je n'ai pas le temps": "je n'ai pas le temps",
    "fatigué": "je suis fatigué",
    "abandonner": "je veux abandonner",
    "peur soutenance": "j'ai peur de la soutenance",

    # --- Aide ---
    "aide": "aide",
    "help": "aide",
    "explique": "explique moi",
    "je comprends pas": "je ne comprends pas",
    "question": "j'ai une question",

    # --- PFE ---
    "pfe": "qu'est ce qu'un pfe",
    "projet fin d'etude": "qu'est ce qu'un pfe",

    # --- Soutenance ---
    "jury": "questions jury",
    "soutenance": "slides soutenance",
    "slides": "slides soutenance",

    # --- Encadrant ---
    "encadrant": "encadrant",
    "prof": "encadrant",
     "temps": "planning pfe 4 mois",
    "terminer à temps": "planning pfe 4 mois",
    "comment finir à temps": "planning pfe 4 mois",
    "je n'ai pas le temps": "planning pfe 4 mois",
    "je suis en retard": "planning pfe 4 mois",
    "retard pfe": "planning pfe 4 mois",
    "organisation": "planning pfe 4 mois",
    "planning": "planning pfe 4 mois",
    "gestion du temps": "planning pfe 4 mois",
    "deadline": "planning pfe 4 mois",

    # =============================================================================
    # ❓ QUESTIONS SIMILAIRES (TRÈS IMPORTANT)
    # =============================================================================

    "comment terminer dans le temps": "planning pfe 4 mois",
    "je vais pas finir": "planning pfe 4 mois",
    "je suis lent": "planning pfe 4 mois",
    "trop de travail": "planning pfe 4 mois",

    # =============================================================================
    # 🎯 SUJET PFE
    # =============================================================================

    "sujet": "comment choisir un bon sujet de pfe",
    "choix sujet": "comment choisir un bon sujet de pfe",
    "idée": "mon idée est-elle trop simple pour un pfe de master",
    "pfe idée": "mon idée est-elle trop simple pour un pfe de master",
    "problème sujet": "comment choisir un bon sujet de pfe",

    # =============================================================================
    # 🧠 PROBLÉMATIQUE
    # =============================================================================

    "problème": "comment formuler une bonne problématique",
    "question de recherche": "comment formuler une bonne problématique",
    "problématique pfe": "comment formuler une bonne problématique",

    # =============================================================================
    # 💻 TECHNOLOGIES
    # =============================================================================

    "web": "technologies web pfe",
    "site web": "technologies web pfe",
    "application web": "technologies web pfe",
    "backend": "technologies web pfe",
    "frontend": "technologies web pfe",

    "ia": "tensorflow ou pytorch",
    "ai": "tensorflow ou pytorch",
    "machine learning": "tensorflow ou pytorch",

    "base de données": "sql ou nosql",
    "database": "sql ou nosql",
    "sql": "sql ou nosql",
    "nosql": "sql ou nosql",

    # =============================================================================
    # 📝 RAPPORT
    # =============================================================================

    "rapport": "structure rapport pfe uc",
    "mémoire": "structure rapport pfe uc",
    "chapitre": "structure rapport pfe uc",
    "écrire rapport": "structure rapport pfe uc",

    # =============================================================================
    # 🎤 SOUTENANCE
    # =============================================================================

    "soutenance": "slides soutenance",
    "presentation": "slides soutenance",
    "slides": "slides soutenance",
    "jury": "questions jury pfe",
    "questions jury": "questions jury pfe",

    # =============================================================================
    # 😟 BLOCAGE / MOTIVATION
    # =============================================================================

    "je suis bloqué": "je suis bloqué",
    "bloqué": "je suis bloqué",
    "je comprends pas": "je ne comprends pas",
    "je ne comprends pas": "je ne comprends pas",
    "je suis perdu": "je ne sais pas par où commencer",
    "je ne sais pas": "je ne sais pas par où commencer",

    "je veux abandonner": "je veux abandonner",
    "fatigué": "je suis fatigué",
    "stress": "j'ai peur de la soutenance",

    # =============================================================================
    # 🤝 ENCADRANT
    # =============================================================================

    "encadrant": "relation encadrant",
    "prof": "relation encadrant",
    "il ne répond pas": "encadrant ne répond pas",
    "pas de réponse": "encadrant ne répond pas",

    # =============================================================================
    # ❓ GÉNÉRAL
    # =============================================================================

    "pfe": "qu'est ce qu'un pfe",
    "c'est quoi pfe": "qu'est ce qu'un pfe",
    "aide": "aide",
    "help": "aide",
    "hackathon": "donne moi des projets pour le hackaton",
    "projet hackathon": "donne moi des projets pour le hackaton",
    "idée hackathon": "donne moi des projets pour le hackaton",

    # IA basics
    "ia commencer": "je veux faire un projet en ia par où commencer",
    "début ia": "je veux faire un projet en ia par où commencer",
    "machine learning deep learning différence": "différence entre ai machine learning et deep learning",
      "word": "j'ai un problème avec la mise en page word tout se décale",
    "mise en page": "j'ai un problème avec la mise en page word tout se décale",
    "décalage word": "j'ai un problème avec la mise en page word tout se décale",
    "format word": "j'ai un problème avec la mise en page word tout se décale",

    "numéroter pages": "comment numéroter les pages à partir de l'introduction",
    "pagination": "comment numéroter les pages à partir de l'introduction",
    "page début": "comment numéroter les pages à partir de l'introduction",

    "images floues": "mes images sont floues dans le pdf",
    "qualité images": "mes images sont floues dans le pdf",
    "pdf qualité": "mes images sont floues dans le pdf",

    "sommaire": "mon sommaire ne se met pas à jour automatiquement",
    "table des matières": "mon sommaire ne se met pas à jour automatiquement",
    "toc": "mon sommaire ne se met pas à jour automatiquement",

    "page paysage": "comment mettre une page en paysage dans word",
    "orientation page": "comment mettre une page en paysage dans word",

    "word plante": "word plante je risque de perdre mon travail",
    "perte fichier": "word plante je risque de perdre mon travail",
    "bug word": "word plante je risque de perdre mon travail",

    # =============================================================================
    # 🎨 DESIGN / UI / SLIDES
    # =============================================================================

    "couleurs slides": "quelles couleurs pour mes slides",
    "palette couleur": "quelles couleurs pour mes slides",
    "design slides": "quelles couleurs pour mes slides",

    "interface moche": "mon interface est moche comment l'améliorer",
    "ui design": "mon interface est moche comment l'améliorer",
    "améliorer design": "mon interface est moche comment l'améliorer",

    "taille police": "quelle taille de police pour soutenance",
    "police slides": "quelle taille de police pour soutenance",
    "présentation police": "quelle taille de police pour soutenance",

    # =============================================================================
    # 🧩 UML / ARCHITECTURE
    # =============================================================================

    "uml": "je dois faire un diagramme uml mais je suis perdu",
    "diagramme uml": "je dois faire un diagramme uml mais je suis perdu",
    "cas d'utilisation": "je dois faire un diagramme uml mais je suis perdu",

    "diagramme classes": "différence entre diagramme de classes et mcd",
    "mcd": "différence entre diagramme de classes et mcd",
    "modèle données": "différence entre diagramme de classes et mcd",

    "architecture application": "comment représenter l'architecture de mon application",
    "architecture système": "comment représenter l'architecture de mon application",
    "backend frontend": "comment représenter l'architecture de mon application",

    # =============================================================================
    # 🚫 PLAGIAT
    # =============================================================================

    "plagiat": "qu'est-ce qui est considéré comme du plagiat",
    "copie rapport": "qu'est-ce qui est considéré comme du plagiat",
    "citation": "qu'est-ce qui est considéré comme du plagiat",

    "chatgpt plagiat": "j'ai utilisé chatgpt est-ce du plagiat",
    "ia rapport": "j'ai utilisé chatgpt est-ce du plagiat",

    "taux plagiat": "mon taux de plagiat est élevé",
    "compilatio": "mon taux de plagiat est élevé",
    "turnitin": "mon taux de plagiat est élevé",

    # =============================================================================
    # 🛠️ DEBUG / DEV
    # =============================================================================

    "code bug": "mon code ne fonctionne plus après mise à jour",
    "erreur code": "mon code ne fonctionne plus après mise à jour",
    "dépendance": "mon code ne fonctionne plus après mise à jour",

    "cors": "erreur cors policy",
    "api error": "erreur cors policy",
    "backend erreur": "erreur cors policy",

    "site responsive": "mon site n'est pas responsive",
    "mobile design": "mon site n'est pas responsive",
    "css problème": "mon site n'est pas responsive",

    # =============================================================================
    # ⏳ TEMPS / STRESS / ORGANISATION
    # =============================================================================

    "retard pfe": "je suis en retard sur mon pfe",
    "je suis en retard": "je suis en retard sur mon pfe",
    "deadline": "je suis en retard sur mon pfe",

    "gestion temps": "je passe trop de temps sur un détail",
    "perfectionnisme": "je passe trop de temps sur un détail",
    "bloqué détail": "je passe trop de temps sur un détail",

    "dernière semaine": "dernière semaine avant rendu",
    "stress pfe": "dernière semaine avant rendu",
    "panic soutenance": "dernière semaine avant rendu",


}


class KnowledgeBase:
    """
    Gère la base de connaissances de l'Université Centrale.
    Fournit une recherche par correspondance exacte et par mots-clés.
    """

    def __init__(self):
        self.kb = KNOWLEDGE_BASE
        self.keywords = KEYWORD_MAPPING

    def find_answer(self, query: str) -> Optional[str]:
        """
        Cherche une réponse dans la base de connaissances.
        
        Stratégie :
        1. Correspondance exacte (après normalisation)
        2. Correspondance par sous-chaîne sur les clés
        3. Correspondance par mots-clés
        
        Args:
            query: La question posée par l'étudiant
            
        Returns:
            La réponse si trouvée, None sinon
        """
        # Normalisation de la requête
        normalized_query = query.lower().strip()
        # Suppression de la ponctuation
        normalized_query = re.sub(r'[?!.,;:]', '', normalized_query)

        # 1. Correspondance exacte
        if normalized_query in self.kb:
            return self.kb[normalized_query]

        # 2. Correspondance par sous-chaîne sur les clés de la base
        for key, answer in self.kb.items():
            if key in normalized_query or normalized_query in key:
                return answer

        # 3. Correspondance par mots-clés
        for keyword, kb_key in self.keywords.items():
            if keyword in normalized_query:
                if kb_key in self.kb:
                    return self.kb[kb_key]

        # 4. Recherche de mots individuels significatifs (au moins 4 caractères)
        words = [w for w in normalized_query.split() if len(w) >= 4]
        for word in words:
            for keyword, kb_key in self.keywords.items():
                if word in keyword or keyword in word:
                    if kb_key in self.kb:
                        return self.kb[kb_key]

        return None  # Aucune correspondance trouvée → DialoGPT prendra le relais


# Instance singleton de la base de connaissances
knowledge_base = KnowledgeBase()
