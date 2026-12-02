from fastapi import FastAPI
from app.core.logging import logger

app = FastAPI(
    title="WinDoor AI",
    description="AI-powered business management system for doors and windows",
    version="1.0.0"
)

#log application startup
logger.info("WinDoor AI application initialized")

@app.get("/")
def root():
    logger.info("Root endpoint accessed")
    return {
        "message": "Welcome to WinDoor AI",
        "application": "WinDoor AI",
        "status": "running"
    }

@app.get("/health")
def health_check():
    logger.info("Health check requested")
    return{
        "status": "healthy",
        "database": "not_connected"
    }