
from fastapi import FastAPI

from app.core.config import settings
from app.api.v1.router import api_router


app = FastAPI(
    title=settings.APP_NAME,
    description="Backend API for the MerkatoOS business management system",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to MerkatoOS API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


app.include_router(
    api_router,
    prefix=settings.API_V1_PREFIX
)