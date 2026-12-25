"""La logique de « Mon dossier », sans HTTP : appelée par les routes, testable seule."""

import uuid

from sqlalchemy.orm import Session

from app.models import Etudiant
from app.schemas import EtudiantCreation, EtudiantModification

# Champs que l'étudiant a le droit de vider (les autres sont obligatoires)
CHAMPS_FACULTATIFS = {"heures_job_semaine"}


class ChampObligatoireVide(ValueError):
    """Levée quand on essaie de vider un champ obligatoire."""

    def __init__(self, champ: str) -> None:
        super().__init__(f"Le champ {champ} ne peut pas être vide")
        self.champ = champ


def departement_depuis_code_postal(code_postal: str) -> str:
    """31400 -> "31", 14000 -> "14". Cas particuliers : Corse et outre-mer."""
    if code_postal.startswith("97"):  # outre-mer : 971, 972...
        return code_postal[:3]
    if code_postal.startswith("20"):  # Corse : 2A (Ajaccio) ou 2B (Bastia)
        return "2A" if int(code_postal) < 20200 else "2B"
    return code_postal[:2]


def creer(db: Session, donnees: EtudiantCreation) -> Etudiant:
    """Crée le dossier et calcule le département."""
    etudiant = Etudiant(
        **donnees.model_dump(),
        departement=departement_depuis_code_postal(donnees.code_postal),
    )
    db.add(etudiant)
    db.commit()
    db.refresh(etudiant)  # recharge les champs remplis par la base (id, dates)
    return etudiant


def lire(db: Session, etudiant_id: uuid.UUID) -> Etudiant | None:
    """Renvoie le dossier, ou None s'il n'existe pas."""
    return db.get(Etudiant, etudiant_id)


def modifier(db: Session, etudiant: Etudiant, donnees: EtudiantModification) -> Etudiant:
    """Change seulement les champs envoyés ; recalcule le département si besoin."""
    changements = donnees.model_dump(exclude_unset=True)  # seulement les champs envoyés
    for champ, valeur in changements.items():
        if valeur is None and champ not in CHAMPS_FACULTATIFS:
            raise ChampObligatoireVide(champ)
        setattr(etudiant, champ, valeur)
    if "code_postal" in changements:
        etudiant.departement = departement_depuis_code_postal(etudiant.code_postal)
    db.commit()
    db.refresh(etudiant)
    return etudiant


def supprimer(db: Session, etudiant: Etudiant) -> None:
    """Supprime définitivement le dossier."""
    db.delete(etudiant)
    db.commit()