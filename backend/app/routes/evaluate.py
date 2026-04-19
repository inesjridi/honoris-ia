# =============================================================================
# Honoris AI — Route : Évaluation de PFE
# Endpoint POST /api/evaluate
# =============================================================================

from fastapi import APIRouter, HTTPException
import logging

from app.models.schemas import EvaluateRequest, EvaluateResponse
from app.services.evaluation_service import evaluation_service

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/evaluate", response_model=EvaluateResponse, summary="Évaluer une idée de PFE")
async def evaluate_endpoint(request: EvaluateRequest):
    """
    Évalue une idée de PFE selon 9 critères académiques.
    Retourne un score, des forces, des faiblesses et des recommandations.
    """
    try:
        logger.info(f"Évaluation du projet : '{request.title}' (Filière: {request.field})")
        
        result = evaluation_service.evaluate_pfe_idea(
            title=request.title,
            field=request.field,
            description=request.description
        )
        
        return result
        
    except Exception as e:
        logger.error(f"Erreur dans /evaluate : {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Erreur lors de l'évaluation : {str(e)}"
        )
