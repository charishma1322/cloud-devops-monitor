
from fastapi import FastAPI
from datetime import datetime, timezone

app = FastAPI(
    title="Cloud DevOps Monitor",
    description="Application deployment and monitoring system",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "project": "Cloud DevOps Monitor",
        "message": "Application is running!",
        "status": "Online"
    }

@app.get("/health")
def health_check():
    return {
        "status": "Healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

@app.get("/info")
def application_info():
    return {
        "application": "Cloud DevOps Monitor",
        "framework": "FastAPI",
        "version": "1.0.0",
        "environment": "Cloud Ready"
    }
