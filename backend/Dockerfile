# =============================================================================
# Honoris AI — Dockerfile Backend
# Conteneurise l'API FastAPI avec DialoGPT
# =============================================================================

FROM python:3.11-slim

# Métadonnées
LABEL maintainer="Université Centrale de Tunisie"
LABEL description="Honoris AI — Supervisor Académique Backend"

# Répertoire de travail
WORKDIR /app

# Copier et installer les dépendances en premier (cache Docker optimal)
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip \
 && pip install --no-cache-dir -r requirements.txt

# Copier le code de l'application
COPY app/ ./app/

# Exposer le port
EXPOSE 8000

# Variables d'environnement par défaut
ENV HOST=0.0.0.0
ENV PORT=8000
ENV DIALOGPT_MODEL=microsoft/DialoGPT-small

# Commande de démarrage
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
