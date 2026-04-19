# =============================================================================
# Honoris AI — Route : Chatbot
# Endpoint POST /api/chat pour interagir avec le superviseur IA
# =============================================================================

from fastapi import APIRouter, HTTPException
import logging

from app.models.schemas import ChatRequest, ChatResponse
from app.services.chatbot_service import chatbot_service

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/chat", response_model=ChatResponse, summary="Dialoguer avec Prof. Honoris")
async def chat_endpoint(request: ChatRequest):
    """
    Endpoint principal du chatbot.
    
    - Cherche d'abord dans la base de connaissances
    - Utilise DialoGPT si aucune réponse n'est trouvée
    - Maintient le contexte de conversation via l'historique
    """
    try:
        logger.info(f"Message reçu : '{request.message[:50]}...' (historique: {len(request.history)} msgs)")
        
        # Conversion de l'historique Pydantic en dicts Python
        history_dicts = [
            {"role": msg.role, "content": msg.content}
            for msg in request.history
        ]
        
        # Génération de la réponse
        result = chatbot_service.generate_response(
            user_message=request.message,
            history=history_dicts
        )
        
        return ChatResponse(
            response=result["response"],
            source=result.get("source", "ia")
        )
        
    except Exception as e:
        logger.error(f"Erreur dans l'endpoint /chat : {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Erreur lors de la génération de la réponse : {str(e)}"
        )
