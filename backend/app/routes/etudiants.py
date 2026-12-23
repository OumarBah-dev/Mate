import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Etudiant
from app.schemas import EtudiantCreation, EtudiantLecture, EtudiantModification

router = APIRouter(prefix="/etudiants", tags=["Mon dossier"])

# "Une session de base de données, fournie par get_db" : FastAPI l'ouvre et la ferme pour nous.
Db = Annotated[Session, Depends(get_db)]


def departement_depuis_code_postal(code_postal: str) -> str:
    """31400 -> "31", 14000 -> "14". Cas particuliers : Corse et outre-mer."""
    if code_postal.startswith("97"):  # outre-mer : 971, 972...
        return code_postal[:3]
    if code_postal.startswith("20"):  # Corse : 2A (Ajaccio) ou 2B (Bastia)
        return "2A" if int(code_postal) < 20200 else "2B"
    return code_postal[:2]


def _trouver_ou_404(db: Session, etudiant_id: uuid.UUID) -> Etudiant:
    etudiant = db.get(Etudiant, etudiant_id)
    if etudiant is None:
        raise HTTPException(status_code=404, detail="Dossier introuvable")
    return etudiant


@router.post("", response_model=EtudiantLecture, status_code=status.HTTP_201_CREATED)
def creer_dossier(donnees: EtudiantCreation, db: Db) -> Etudiant:
    etudiant = Etudiant(
        **donnees.model_dump(),
        departement=departement_depuis_code_postal(donnees.code_postal),
    )
    db.add(etudiant)
    db.commit()
    db.refresh(etudiant)  # recharge les champs remplis par la base (id, dates)
    return etudiant


@router.get("/{etudiant_id}", response_model=EtudiantLecture)
def lire_dossier(etudiant_id: uuid.UUID, db: Db) -> Etudiant:
    return _trouver_ou_404(db, etudiant_id)


@router.patch("/{etudiant_id}", response_model=EtudiantLecture)
def modifier_dossier(etudiant_id: uuid.UUID, donnees: EtudiantModification, db: Db) -> Etudiant:
    etudiant = _trouver_ou_404(db, etudiant_id)
    changements = donnees.model_dump(exclude_unset=True)  # seulement les champs envoyés
    for champ, valeur in changements.items():
        if valeur is None and champ != "heures_job_semaine":
            raise HTTPException(status_code=422, detail=f"Le champ {champ} ne peut pas être vide")
        setattr(etudiant, champ, valeur)
    if "code_postal" in changements:
        etudiant.departement = departement_depuis_code_postal(etudiant.code_postal)
    db.commit()
    db.refresh(etudiant)
    return etudiant


@router.delete("/{etudiant_id}", status_code=status.HTTP_204_NO_CONTENT)
def supprimer_dossier(etudiant_id: uuid.UUID, db: Db) -> None:
    etudiant = _trouver_ou_404(db, etudiant_id)
    db.delete(etudiant)
    db.commit()