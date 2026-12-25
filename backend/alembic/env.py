from logging.config import fileConfig

from alembic import context

from app import models  # noqa: F401  (importe les tables pour qu'Alembic les connaisse)
from app.database import Base, engine

config = context.config

# Affiche les messages d'Alembic dans le terminal (réglages dans alembic.ini)
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Ce qu'Alembic compare à la base pour écrire les migrations : toutes nos tables.
target_metadata = Base.metadata


def run_migrations_online() -> None:
    """Se connecte à la base (même moteur que l'API) et applique les migrations."""
    with engine.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


run_migrations_online()