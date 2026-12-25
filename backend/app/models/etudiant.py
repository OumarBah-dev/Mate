import uuid
from datetime import date, datetime

from sqlalchemy import Date, DateTime, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Etudiant(Base):
    """Le dossier d'un étudiant (F1 - Mon dossier).

    Collecte minimale : pas de nom, pas de numéro de passeport, pas d'adresse complète.
    Le code postal suffit pour connaître la ville et le département.
    """

    __tablename__ = "etudiants"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)

    # Langue préférée : "fr" ou "en"
    langue: Mapped[str] = mapped_column(String(2), default="fr")

    # Où il habite
    ville: Mapped[str] = mapped_column(String(100))
    code_postal: Mapped[str] = mapped_column(String(5))
    departement: Mapped[str] = mapped_column(String(3))  # calculé depuis le code postal

    # Ses études
    universite: Mapped[str] = mapped_column(String(200))
    formation: Mapped[str] = mapped_column(String(200))
    annee_etude: Mapped[int] = mapped_column(Integer)  # 1 = Licence 1, 4 = Master 1...

    # Son titre de séjour
    titre_sejour_type: Mapped[str] = mapped_column(String(50))
    titre_sejour_expiration: Mapped[date] = mapped_column(Date)

    # Job étudiant (vide s'il n'en a pas)
    heures_job_semaine: Mapped[int | None] = mapped_column(Integer, nullable=True)

    # Rempli automatiquement par la base
    cree_le: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    modifie_le: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )