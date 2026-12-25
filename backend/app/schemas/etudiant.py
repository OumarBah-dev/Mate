import uuid
from datetime import date, datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


class Langue(str, Enum):
    fr = "fr"
    en = "en"


class TypeTitreSejour(str, Enum):
    visa_vls_ts = "visa_vls_ts"  # visa long séjour valant titre de séjour
    carte_etudiant = "carte_etudiant"  # carte de séjour temporaire "étudiant"
    carte_pluriannuelle = "carte_pluriannuelle"  # carte pluriannuelle "étudiant"
    aps = "aps"  # autorisation provisoire de séjour (après le diplôme)
    recepisse = "recepisse"  # récépissé en attente de la carte
    autre = "autre"


class EtudiantCreation(BaseModel):
    """Ce que l'étudiant envoie pour créer son dossier."""

    langue: Langue = Langue.fr
    ville: str = Field(min_length=1, max_length=100)
    code_postal: str = Field(pattern=r"^\d{5}$")  # exactement 5 chiffres
    universite: str = Field(min_length=1, max_length=200)
    formation: str = Field(min_length=1, max_length=200)
    annee_etude: int = Field(ge=1, le=8)
    titre_sejour_type: TypeTitreSejour
    titre_sejour_expiration: date
    heures_job_semaine: int | None = Field(default=None, ge=0, le=60)


class EtudiantModification(BaseModel):
    """Pour modifier : tous les champs sont facultatifs, on n'envoie que ce qui change."""

    langue: Langue | None = None
    ville: str | None = Field(default=None, min_length=1, max_length=100)
    code_postal: str | None = Field(default=None, pattern=r"^\d{5}$")
    universite: str | None = Field(default=None, min_length=1, max_length=200)
    formation: str | None = Field(default=None, min_length=1, max_length=200)
    annee_etude: int | None = Field(default=None, ge=1, le=8)
    titre_sejour_type: TypeTitreSejour | None = None
    titre_sejour_expiration: date | None = None
    heures_job_semaine: int | None = Field(default=None, ge=0, le=60)


class EtudiantLecture(EtudiantCreation):
    """Ce que l'API renvoie : les champs de création + ceux calculés par le serveur."""

    model_config = ConfigDict(from_attributes=True)  # permet de lire un objet SQLAlchemy

    id: uuid.UUID
    departement: str
    cree_le: datetime
    modifie_le: datetime