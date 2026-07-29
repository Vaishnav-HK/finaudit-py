from fastapi import FastAPI
from app.core.config import settings
from app.api.v1.router import api_router
from app.core.database import Base, engine

# Create tables for SQLite/dev database on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/")
def root():
    return {"message": f"Welcome to {settings.PROJECT_NAME}"}
