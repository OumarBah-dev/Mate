"""Toutes les tables de Mate. Les importer ici permet à Alembic de les trouver."""

from app.models.etudiant import Etudiant

__all__ = ["Etudiant"]