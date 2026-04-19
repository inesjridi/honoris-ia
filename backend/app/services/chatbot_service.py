# =============================================================================
# Honoris AI — Service Chatbot
# Gère le modèle DialoGPT et la logique de génération de réponses
# =============================================================================

import logging
from typing import List, Optional

from app.services.knowledge_base import knowledge_base
from app.core.config import DIALOGPT_MODEL_NAME, GENERATION_CONFIG, AI_SUPERVISOR_NAME

# Configuration du logger
logger = logging.getLogger(__name__)


class ChatbotService:
    """
    Service principal du chatbot Honoris AI.
    
    Stratégie de réponse :
    1. Recherche dans la base de connaissances (réponse immédiate et précise)
    2. Si non trouvée → utilise DialoGPT avec un contexte enrichi
    """

    def __init__(self):
        """Initialise le service. Le modèle est chargé de manière paresseuse (lazy loading)."""
        self.model = None
        self.tokenizer = None
        self.model_loaded = False
        self.model_name = DIALOGPT_MODEL_NAME

        # Message système définissant le persona du chatbot
        self.system_persona = (
            f"Je suis {AI_SUPERVISOR_NAME}, superviseur académique IA de l'Université Centrale de Tunisie. "
            "Je suis spécialisé dans l'accompagnement des étudiants pour leurs Projets de Fin d'Études (PFE). "
            "Je réponds en français de manière professionnelle, bienveillante et précise."
        )

    def _load_model(self):
        """
        Charge le modèle DialoGPT depuis Hugging Face.
        Le chargement est effectué une seule fois (lazy loading).
        """
        if self.model_loaded:
            return

        try:
            logger.info(f"Chargement du modèle {self.model_name}...")
            from transformers import AutoModelForCausalLM, AutoTokenizer
            import torch

            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            self.model = AutoModelForCausalLM.from_pretrained(self.model_name)

            # DialoGPT n'a pas de token de padding par défaut → on utilise EOS
            self.tokenizer.pad_token = self.tokenizer.eos_token

            self.model_loaded = True
            logger.info(f"✅ Modèle {self.model_name} chargé avec succès.")

        except Exception as e:
            logger.error(f"❌ Erreur lors du chargement du modèle : {e}")
            raise RuntimeError(f"Impossible de charger le modèle DialoGPT : {e}")

    def generate_response(
        self,
        user_message: str,
        history: Optional[List[dict]] = None
    ) -> dict:
        """
        Génère une réponse pour le message de l'étudiant.
        
        Logique :
        1. Cherche d'abord dans la base de connaissances (rapide et précis)
        2. Si aucune correspondance, utilise DialoGPT
        
        Args:
            user_message: Le message de l'étudiant
            history: Historique de conversation [{"role": "user/assistant", "content": "..."}]
            
        Returns:
            dict avec 'response' (str) et 'source' ('knowledge_base' ou 'ia')
        """
        if history is None:
            history = []

        # --- Étape 1 : Chercher dans la base de connaissances ---
        kb_answer = knowledge_base.find_answer(user_message)
        if kb_answer:
            logger.info("Réponse fournie par la base de connaissances.")
            return {"response": kb_answer, "source": "knowledge_base"}

        # --- Étape 2 : Utiliser DialoGPT ---
        try:
            self._load_model()
            response = self._generate_with_dialogpt(user_message, history)
            return {"response": response, "source": "ia"}

        except RuntimeError as e:
            # Si le modèle ne peut pas être chargé, réponse de fallback
            logger.warning(f"Fallback utilisé car le modèle n'est pas disponible : {e}")
            return {
                "response": self._fallback_response(user_message),
                "source": "fallback"
            }

    def _generate_with_dialogpt(
        self,
        user_message: str,
        history: List[dict]
    ) -> str:
        """
        Utilise DialoGPT pour générer une réponse contextuelle.
        
        Gère l'historique de conversation via la concaténation des tokens
        (technique recommandée par la documentation officielle DialoGPT).
        
        Args:
            user_message: Message actuel de l'utilisateur
            history: Historique de conversation
            
        Returns:
            Réponse générée par DialoGPT
        """
        import torch

        # Construction du contexte : persona + historique + message actuel
        # DialoGPT sépare les tours avec le token EOS
        context_parts = []

        # Ajout du persona système (contextualisé)
        context_parts.append(self.system_persona)

        # Ajout des derniers messages de l'historique (max 3 tours pour éviter le dépassement)
        recent_history = history[-6:] if len(history) > 6 else history
        for msg in recent_history:
            role_prefix = "Étudiant" if msg.get("role") == "user" else AI_SUPERVISOR_NAME
            context_parts.append(f"{role_prefix}: {msg.get('content', '')}")

        # Ajout du message actuel
        context_parts.append(f"Étudiant: {user_message}")
        context_parts.append(f"{AI_SUPERVISOR_NAME}:")

        # Construction du prompt complet
        full_prompt = "\n".join(context_parts)

        # Tokenisation de l'entrée
        input_ids = self.tokenizer.encode(
            full_prompt + self.tokenizer.eos_token,
            return_tensors="pt",
            max_length=512,
            truncation=True
        )

        # Génération de la réponse
        with torch.no_grad():
            output_ids = self.model.generate(
                input_ids,
                **GENERATION_CONFIG
            )

        # Décodage : on extrait uniquement les nouveaux tokens (la réponse)
        # en excluant les tokens d'entrée
        new_tokens = output_ids[:, input_ids.shape[-1]:]
        response = self.tokenizer.decode(new_tokens[0], skip_special_tokens=True).strip()

        # Nettoyage de la réponse
        response = self._clean_response(response, user_message)

        return response if response else self._fallback_response(user_message)

    def _clean_response(self, response: str, original_query: str) -> str:
        """
        Nettoie et améliore la réponse générée par DialoGPT.
        
        Args:
            response: Réponse brute du modèle
            original_query: Question originale (pour le contexte)
            
        Returns:
            Réponse nettoyée
        """
        # Suppression des artefacts courants de DialoGPT
        response = response.strip()

        # Si la réponse est trop courte ou vide, utiliser le fallback
        if len(response) < 10:
            return self._fallback_response(original_query)

        # Capitaliser la première lettre
        if response:
            response = response[0].upper() + response[1:]

        return response

    def _fallback_response(self, user_message: str) -> str:
        """
        Réponse de secours quand le modèle n'est pas disponible ou ne génère pas de réponse.
        
        Args:
            user_message: Message de l'utilisateur
            
        Returns:
            Réponse générique mais utile
        """
        return (
            "Je suis désolé, je n'ai pas pu générer une réponse précise à votre question. "
            "Voici ce que je vous suggère :\n\n"
            "• **Reformulez votre question** de manière plus spécifique\n"
            "• **Consultez votre encadrant** pédagogique pour des questions complexes\n"
            "• **Utilisez les outils** d'évaluation ou de guide de cette plateforme\n\n"
            "Je reste à votre disposition pour toute question sur votre PFE ! 🎓"
        )


# Instance singleton du service chatbot (partagée entre les requêtes)
chatbot_service = ChatbotService()
