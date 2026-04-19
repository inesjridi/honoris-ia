# =============================================================================
# Honoris AI — Configuration Centrale
# Constantes, chemins et paramètres globaux de l'application
# =============================================================================

import os
from pathlib import Path

# --- Chemins de base ---
BASE_DIR = Path(__file__).resolve().parent.parent.parent  # /backend/
APP_DIR = BASE_DIR / "app"
DATA_DIR = APP_DIR / "data"
MODELS_DIR = BASE_DIR.parent / "models"  # /models/ à la racine du projet

# --- Configuration du modèle de langage ---
# Utiliser "microsoft/DialoGPT-small" pour des machines moins puissantes
DIALOGPT_MODEL_NAME = os.getenv("DIALOGPT_MODEL", "microsoft/DialoGPT-medium")

# Longueur maximale de la séquence d'entrée (en tokens)
MAX_INPUT_LENGTH = 512

# Longueur maximale de la réponse générée
MAX_NEW_TOKENS = 200

# Paramètres de génération du modèle
GENERATION_CONFIG = {
    "max_new_tokens": MAX_NEW_TOKENS,
    "pad_token_id": 50256,          # EOS token de GPT-2/DialoGPT
    "do_sample": True,              # Activation de l'échantillonnage stochastique
    "top_k": 50,                    # Top-K sampling
    "top_p": 0.95,                  # Nucleus sampling
    "temperature": 0.7,             # Créativité de la réponse (0=déterministe, 1=très créatif)
    "repetition_penalty": 1.3,      # Pénalise les répétitions
    "no_repeat_ngram_size": 3,      # Évite les n-grammes répétitifs
}

# --- Configuration du serveur ---
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", 8000))

# --- Fichier de données ---
PFE_DATABASE_PATH = DATA_DIR / "pfe_database.json"

# --- Paramètres de l'université ---
UNIVERSITY_NAME = "Université Centrale de Tunisie"
UNIVERSITY_NETWORK = "Honoris United Universities"
AI_SUPERVISOR_NAME = "Prof. Honoris"
