import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Etudiant
from app.schemas import EtudiantCreation, EtudiantLecture, EtudiantModification
from app.services import dossier

router = APIRouter(prefix="/etudiants", tags=["Mon dossier"])

# "Une session de base de données, fournie par get_db" : FastAPI l'ouvre et la ferme pour nous.
Db = Annotated[Session, Depends(get_db)]


def _trouver_ou_404(db: Session, etudiant_id: uuid.UUID) -> Etudiant:
    etudiant = dossier.lire(db, etudiant_id)
    if etudiant is None:
        raise HTTPException(status_code=404, detail="Dossier introuvable")
    return etudiant


@router.post("", response_model=EtudiantLecture, status_code=status.HTTP_201_CREATED)
def creer_dossier(donnees: EtudiantCreation, db: Db) -> Etudiant:
    return dossier.creer(db, donnees)


@router.get("/{etudiant_id}", response_model=EtudiantLecture)
def lire_dossier(etudiant_id: uuid.UUID, db: Db) -> Etudiant:
    return _trouver_ou_404(db, etudiant_id)


@router.patch("/{etudiant_id}", response_model=EtudiantLecture)
def modifier_dossier(etudiant_id: uuid.UUID, donnees: EtudiantModification, db: Db) -> Etudiant:
    etudiant = _trouver_ou_404(db, etudiant_id)
    try:
        return dossier.modifier(db, etudiant, donnees)
    except dossier.ChampObligatoireVide as erreur:
        raise HTTPException(status_code=422, detail=str(erreur)) from erreur


@router.delete("/{etudiant_id}", status_code=status.HTTP_204_NO_CONTENT)
def supprimer_dossier(etudiant_id: uuid.UUID, db: Db) -> None:
    dossier.supprimer(db, _trouver_ou_404(db, etudiant_id))