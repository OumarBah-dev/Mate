"""Ce que l'API accepte et renvoie (modèles Pydantic)."""

from app.schemas.etudiant import (
    EtudiantCreation,
    EtudiantLecture,
    EtudiantModification,
    Langue,
    TypeTitreSejour,
)

__all__ = [
    "EtudiantCreation",
    "EtudiantLecture",
    "EtudiantModification",
    "Langue",
    "TypeTitreSejour",
]
