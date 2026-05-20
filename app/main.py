from fastapi import FastAPI

from app.config import get_settings
from app.database import Base, engine
from app.routes import router

settings = get_settings()

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION
)

app.include_router(router)