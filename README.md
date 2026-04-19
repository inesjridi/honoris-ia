# 🎓 Honoris AI — Supervisor Académique
### Plateforme académique IA pour l'Université Centrale de Tunisie
> Membre du réseau **Honoris United Universities**

---

## 📋 Présentation

**Honoris AI** est une plateforme web complète qui agit comme un **superviseur académique intelligent**. Elle aide les étudiants de l'Université Centrale de Tunisie dans leurs Projets de Fin d'Études (PFE) grâce à l'intelligence artificielle (DialoGPT).

### ✨ Fonctionnalités

| Fonctionnalité | Description |
|---|---|
| 💬 **Chat IA** | Discutez avec Prof. Honoris, votre superviseur IA |
| 📊 **Évaluation PFE** | Score, forces, faiblesses et recommandations |
| 🗺️ **Guide de Projet** | Planning semaine par semaine adapté |
| 🎤 **Coach Soutenance** | Plan de slides, script et conseils de posture |
| 📚 **Bibliothèque PFE** | 12 anciens projets pour s'inspirer |

### 🏗️ Architecture

```
Navigateur (Frontend HTML/CSS/JS)
        ↕ fetch() / REST API
Backend FastAPI (Python) → Modèle DialoGPT (Hugging Face)
```

---

## ⚙️ Prérequis

- **Python** 3.9 ou supérieur
- **pip** (gestionnaire de paquets Python)
- **8 Go de RAM** minimum (pour DialoGPT-medium) — utilisez `DialoGPT-small` si moins
- **~500 Mo d'espace disque** pour le modèle (téléchargé automatiquement)
- **Connexion internet** pour le premier lancement (téléchargement du modèle)

---

## 🚀 Installation et Lancement

### Étape 1 — Cloner ou télécharger le projet

```bash
# Si vous avez Git
git clone <url-du-repo> honoris-ai-supervisor
cd honoris-ai-supervisor

# Ou décompressez l'archive ZIP dans un dossier
```

### Étape 2 — Installer le Backend Python

```bash
# Aller dans le dossier backend
cd backend

# Créer un environnement virtuel Python (recommandé)
python -m venv venv

# Activer l'environnement virtuel
# Sur Linux/Mac :
source venv/bin/activate
# Sur Windows :
venv\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt
```

> ⚠️ **Note :** L'installation de `torch` peut prendre quelques minutes selon votre connexion.

### Étape 3 — Configurer les Variables d'Environnement

Le fichier `.env` est déjà prêt. Vous pouvez modifier le modèle utilisé :

```bash
# backend/.env
DIALOGPT_MODEL=microsoft/DialoGPT-small   # Plus rapide, moins de RAM
# ou
DIALOGPT_MODEL=microsoft/DialoGPT-medium  # Meilleure qualité (par défaut)
```

### Étape 4 — Démarrer le Backend

```bash
# Depuis le dossier backend/, avec le venv activé
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

> 📥 **Premier lancement :** DialoGPT sera téléchargé automatiquement (~350 Mo pour small, ~500 Mo pour medium). Soyez patient, cela ne se fait qu'une seule fois.

Vous devriez voir :
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
```

### Étape 5 — Ouvrir le Frontend

**Option A — Directement dans le navigateur** (le plus simple) :
```bash
# Ouvrez le fichier directement dans votre navigateur
# Windows : double-cliquez sur frontend/index.html
# Linux/Mac :
open frontend/index.html
# ou
xdg-open frontend/index.html
```

**Option B — Avec un serveur local** (recommandé pour éviter les problèmes CORS) :
```bash
# Si Python est installé :
cd frontend
python -m http.server 3000
# Puis ouvrez http://localhost:3000 dans votre navigateur

# Ou avec VS Code : installez l'extension "Live Server" et cliquez sur "Go Live"
```

---

## 🌐 Accès à l'API

Une fois le backend lancé, vous pouvez accéder à :

| URL | Description |
|---|---|
| `http://localhost:8000` | Page d'accueil de l'API |
| `http://localhost:8000/api/docs` | Documentation interactive Swagger |
| `http://localhost:8000/api/redoc` | Documentation ReDoc |
| `http://localhost:8000/api/health` | Vérification de l'état |

---

## 📡 Endpoints de l'API

```
POST /api/chat          → Chatbot (message + historique)
POST /api/evaluate      → Évaluation d'idée PFE
POST /api/guide         → Génération de guide de projet
POST /api/presentation  → Coach soutenance
GET  /api/pfe           → Liste des PFE (filtrages possibles)
GET  /api/pfe/{id}      → Détail d'un PFE
```

### Exemples de requêtes

```bash
# Test du chatbot
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Bonjour, comment choisir mon sujet de PFE ?", "history": []}'

# Test de l'évaluation
curl -X POST http://localhost:8000/api/evaluate \
  -H "Content-Type: application/json" \
  -d '{"title": "Mon PFE IA", "field": "Informatique", "description": "Développement dun système de recommandation basé sur le machine learning pour lamélioration de lexpérience utilisateur e-commerce."}'

# Liste des PFE
curl http://localhost:8000/api/pfe

# PFE filtrés par filière
curl "http://localhost:8000/api/pfe?field=Informatique"
```

---

## 🧠 À Propos du Modèle DialoGPT

**DialoGPT** (de Microsoft) est un modèle de langage pré-entraîné basé sur GPT-2, optimisé pour les conversations en langage naturel. Il est entièrement local — **aucune donnée n'est envoyée à des serveurs externes**.

### Performances selon le modèle

| Modèle | RAM requise | Qualité | Vitesse |
|---|---|---|---|
| `DialoGPT-small` | ~2 Go | Bonne | Rapide |
| `DialoGPT-medium` | ~4-5 Go | Très bonne | Modérée |
| `DialoGPT-large` | ~8+ Go | Excellente | Lente |

### Logique de réponse

1. **Base de connaissances** → Réponses instantanées aux questions fréquentes sur l'UC
2. **DialoGPT** → Réponses générées pour toute autre question
3. **Fallback** → Message guidé si le modèle n'est pas disponible

---

## 📁 Structure du Projet

```
honoris-ai-supervisor/
├── backend/
│   ├── app/
│   │   ├── main.py              # Point d'entrée FastAPI
│   │   ├── models/schemas.py    # Modèles Pydantic
│   │   ├── routes/              # Endpoints REST
│   │   ├── services/            # Logique métier + DialoGPT
│   │   ├── data/pfe_database.json  # 12 PFE archivés
│   │   └── core/config.py       # Configuration
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── index.html               # Application SPA
│   ├── css/style.css            # Design UC complet
│   └── js/
│       ├── api.js               # Appels API backend
│       ├── main.js              # Navigation & utilitaires
│       ├── chat.js              # Interface de chat
│       ├── evaluate.js          # Évaluation PFE
│       ├── guide.js             # Guide de projet
│       ├── presentation.js      # Coach soutenance
│       └── library.js           # Bibliothèque PFE
│
└── README.md
```

---

## 🎨 Charte Graphique

La plateforme respecte strictement l'identité visuelle de l'Université Centrale :

- **Rouge principal :** `#E30613`
- **Bleu foncé :** `#0B1E33`
- **Typographie :** Plus Jakarta Sans
- **Design :** Moderne, épuré, cartes avec arrondis et ombres légères

---

## 🛠️ Dépannage

**Le backend ne démarre pas ?**
```bash
# Vérifiez la version Python
python --version  # Doit être >= 3.9

# Réinstallez les dépendances
pip install --upgrade pip
pip install -r requirements.txt
```

**Le modèle prend trop de RAM ?**
```bash
# Éditez backend/.env
DIALOGPT_MODEL=microsoft/DialoGPT-small
```

**Le frontend ne peut pas contacter le backend ?**
- Vérifiez que le backend tourne sur `http://localhost:8000`
- Si vous utilisez un autre port, éditez `frontend/js/api.js` ligne 1 (`API_BASE_URL`)
- Assurez-vous que CORS est activé (il l'est par défaut dans `main.py`)

**Le chatbot répond en anglais ?**
- DialoGPT est entraîné principalement en anglais. La base de connaissances UC répond toujours en français.
- Pour améliorer les réponses françaises, envisagez d'utiliser un modèle multilingue comme `microsoft/DialoGPT-medium` ou `CamemBERT`.

---

## 👥 Crédits

- **Université Centrale de Tunisie** — Honoris United Universities
- **Modèle IA :** Microsoft DialoGPT (Hugging Face Transformers)
- **Framework Backend :** FastAPI + Uvicorn
- **Icônes :** Lucide Icons
- **Typographie :** Plus Jakarta Sans (Google Fonts)

---

*Honoris AI — Supervisor Académique v1.0 — Fait avec ❤️ pour l'excellence académique*
