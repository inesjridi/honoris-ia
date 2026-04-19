# =============================================================================
# Honoris AI — Route : Bibliothèque PFE
# Endpoint GET /api/pfe — Liste et filtre les PFE archivés
# =============================================================================

import json
from fastapi import APIRouter, HTTPException, Query
from typing import Optional
import logging

from app.models.schemas import LibraryResponse, PFEProject
from app.core.config import PFE_DATABASE_PATH

logger = logging.getLogger(__name__)
router = APIRouter()


def load_pfe_database() -> list:
    """Charge la base de données des PFE depuis le fichier JSON."""
    try:
        with open(PFE_DATABASE_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        logger.error(f"Fichier introuvable : {PFE_DATABASE_PATH}")
        return []
    except json.JSONDecodeError as e:
        logger.error(f"Erreur de parsing JSON : {e}")
        return []


@router.get("/pfe", response_model=LibraryResponse, summary="Liste des PFE archivés")
async def get_pfe_library(
    field: Optional[str] = Query(None, description="Filtrer par filière (ex: Informatique)"),
    year: Optional[int] = Query(None, description="Filtrer par année"),
    search: Optional[str] = Query(None, description="Recherche dans les titres et mots-clés")
):
    """
    Retourne la liste des PFE archivés avec possibilité de filtrage.
    
    Paramètres de query optionnels :
    - `field` : Filière (ex: Informatique, Finance, Gestion)
    - `year` : Année du PFE
    - `search` : Recherche textuelle dans les titres et mots-clés
    """
    try:
        # Chargement des données
        all_projects = load_pfe_database()
        
        # Application des filtres
        filtered = all_projects
        
        if field:
            filtered = [
                p for p in filtered
                if field.lower() in p.get("field", "").lower()
            ]
        
        if year:
            filtered = [
                p for p in filtered
                if p.get("year") == year
            ]
        
        if search:
            search_lower = search.lower()
            filtered = [
                p for p in filtered
                if (search_lower in p.get("title", "").lower() or
                    any(search_lower in kw.lower() for kw in p.get("keywords", [])) or
                    search_lower in p.get("abstract", "").lower())
            ]
        
        # Extraction des filières disponibles (pour les filtres du frontend)
        all_fields = sorted(list(set(p.get("field", "") for p in all_projects)))
        
        # Conversion en objets Pydantic
        projects = [PFEProject(**p) for p in filtered]
        
        return LibraryResponse(
            total=len(projects),
            projects=projects,
            fields=all_fields
        )
        
    except Exception as e:
        logger.error(f"Erreur dans /pfe : {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Erreur lors du chargement de la bibliothèque : {str(e)}"
        )


@router.get("/pfe/{pfe_id}", response_model=PFEProject, summary="Détail d'un PFE")
async def get_pfe_detail(pfe_id: int):
    """Retourne les détails d'un PFE spécifique par son ID."""
    try:
        all_projects = load_pfe_database()
        project = next((p for p in all_projects if p.get("id") == pfe_id), None)
        
        if not project:
            raise HTTPException(status_code=404, detail=f"PFE avec l'ID {pfe_id} introuvable")
        
        return PFEProject(**project)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Erreur dans /pfe/{pfe_id} : {e}")
        raise HTTPException(status_code=500, detail=str(e))
