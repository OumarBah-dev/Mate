from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from app.routes import etudiants        

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import models  # noqa: F401  (importe les tables pour que create_all les connaisse)
from app.config import settings
from app.database import Base, engine


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Au démarrage de l'API : crée les tables qui n'existent pas encore."""
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Mate API", version="0.1.0", lifespan=lifespan)

app.include_router(etudiants.router) 
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> dict[str, str]:
    """Vérifie que l'API répond."""
    return {"status": "ok"}