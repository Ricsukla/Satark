
from backend.routes.auth import router as auth_router
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from backend.database import get_db

app = FastAPI(
    title="Satark API",
    description="AI Agent Security, Governance and Forensics Platform",
    version="0.1.0"
)
app.include_router(auth_router)

@app.get("/")
def home():
    return {
        "project": "Satark",
        "tagline": "Intelligence with accountability",
        "status": "Running",
        "version": "0.1.0"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/db-health")
def database_health(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "MySQL",
            "connection": "successful"
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed"
        )