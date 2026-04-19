# =============================================================================
# Honoris AI — Supervisor Académique
# Point d'entrée principal de l'API FastAPI
# Université Centrale de Tunisie
# =============================================================================

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.routes import chat, evaluate, guide, presentation, library

# --- Création de l'application FastAPI ---
app = FastAPI(
    title="Honoris AI — Supervisor Académique",
    description="API pour la plateforme académique IA de l'Université Centrale de Tunisie",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# --- Configuration CORS (Cross-Origin Resource Sharing) ---
# Permet au frontend (servi sur un autre port) d'appeler l'API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En production, remplacer par l'URL du frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Enregistrement des routes (routeurs) ---
app.include_router(chat.router, prefix="/api", tags=["Chatbot"])
app.include_router(evaluate.router, prefix="/api", tags=["Évaluation"])
app.include_router(guide.router, prefix="/api", tags=["Guide de Projet"])
app.include_router(presentation.router, prefix="/api", tags=["Coach Soutenance"])
app.include_router(library.router, prefix="/api", tags=["Bibliothèque PFE"])


@app.get("/", tags=["Santé"])
async def root():
    """Point de vérification de l'état du serveur."""
    return {
        "status": "ok",
        "message": "Honoris AI — Supervisor Académique est opérationnel.",
        "université": "Université Centrale de Tunisie",
        "réseau": "Honoris United Universities"
    }


@app.get("/api/health", tags=["Santé"])
async def health_check():
    """Endpoint de santé pour vérifier que l'API fonctionne."""
    return JSONResponse(content={"status": "healthy", "version": "1.0.0"})
