from collections.abc import Iterator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.config import settings


def _url_sqlalchemy(url: str) -> str:
    """Dit à SQLAlchemy d'utiliser le pilote psycopg (version 3) déjà installé."""
    if url.startswith("postgresql://"):
        return url.replace("postgresql://", "postgresql+psycopg://", 1)
    return url


# Le "moteur" : il sait comment se connecter à PostgreSQL.
engine = create_engine(_url_sqlalchemy(settings.database_url))

# Une "fabrique" de sessions. Une session = une conversation avec la base.
SessionLocal = sessionmaker(bind=engine, autoflush=False)


class Base(DeclarativeBase):
    """Classe mère de toutes nos tables."""


def get_db() -> Iterator[Session]:
    """Ouvre une session pour une requête, puis la ferme quoi qu'il arrive."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()