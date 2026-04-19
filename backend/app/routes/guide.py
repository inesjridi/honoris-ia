# =============================================================================
# Honoris AI — Route : Guide de Projet
# Endpoint POST /api/guide
# =============================================================================

from fastapi import APIRouter, HTTPException
import logging

from app.models.schemas import GuideRequest, GuideResponse
from app.services.guide_service import guide_service

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/guide", response_model=GuideResponse, summary="Générer un guide de projet")
async def guide_endpoint(request: GuideRequest):
    """
    Génère un plan de projet détaillé semaine par semaine
    adapté à la filière et à la méthodologie choisie.
    """
    try:
        logger.info(f"Guide pour : '{request.title}' ({request.methodology}, {request.duration})")
        
        result = guide_service.generate_guide(
            title=request.title,
            field=request.field,
            duration=request.duration,
            methodology=request.methodology
        )
        
        return result
        
    except Exception as e:
        logger.error(f"Erreur dans /guide : {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Erreur lors de la génération du guide : {str(e)}"
        )
