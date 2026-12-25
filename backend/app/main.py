
from fastapi import FastAPI

from backend.app.core.config import settings


app = FastAPI(
    title=settings.APP_NAME,
    description="AI-powered Business Intelligence and Analytics Copilot",
    version="0.1.0",
    debug=settings.DEBUG,
)


@app.get("/")
def root():
    return {
        "message": "Welcome to BI Analytics Copilot",
        "status": "running",
        "version": "0.1.0",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": settings.APP_NAME,
    }
