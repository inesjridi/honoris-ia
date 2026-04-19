# =============================================================================
# Honoris AI — Route : Coach Soutenance
# Endpoint POST /api/presentation
# =============================================================================

from fastapi import APIRouter, HTTPException
import logging

from app.models.schemas import PresentationRequest, PresentationResponse
from app.services.presentation_service import presentation_service

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/presentation", response_model=PresentationResponse, summary="Coach de soutenance")
async def presentation_endpoint(request: PresentationRequest):
    """
    Génère un plan de slides, un script de discours et
    des conseils de posture pour la soutenance de PFE.
    """
    try:
        logger.info(f"Plan soutenance pour : '{request.title}' ({request.duration})")
        
        result = presentation_service.generate_presentation_plan(
            title=request.title,
            duration=request.duration,
            field=request.field
        )
        
        return result
        
    except Exception as e:
        logger.error(f"Erreur dans /presentation : {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Erreur lors de la génération du plan de soutenance : {str(e)}"
        )
