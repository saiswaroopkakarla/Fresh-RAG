from fastapi import FastAPI

from app.config.settings import settings
from app.config.logging import logger

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version
)


@app.on_event("startup")
async def startup_event():
    logger.info("FreshRAG started successfully")


@app.get("/")
async def root():
    return {
        "project": settings.app_name,
        "version": settings.app_version,
        "status": "running"
    }