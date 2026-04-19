#!/usr/bin/env python3
"""
=============================================================================
Honoris AI — Script de Lancement Rapide
Lance le backend FastAPI depuis la racine du projet
Usage : python run.py
=============================================================================
"""

import os
import sys

# Ajouter le dossier backend au PYTHONPATH
backend_path = os.path.join(os.path.dirname(__file__), 'backend')
sys.path.insert(0, backend_path)

if __name__ == "__main__":
    import uvicorn

    print("=" * 60)
    print("🎓 Honoris AI — Supervisor Académique")
    print("   Université Centrale de Tunisie")
    print("   Honoris United Universities")
    print("=" * 60)
    print("📡 Démarrage du serveur sur http://localhost:8000")
    print("📖 Documentation : http://localhost:8000/api/docs")
    print("⏳ Le modèle DialoGPT sera chargé à la première requête.")
    print("   (Téléchargement ~500 Mo au premier lancement)")
    print("=" * 60)

    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        app_dir=backend_path,
        log_level="info"
    )
