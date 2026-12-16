from fastapi import FastAPI
from app.core.config import settings

from app.routers import doctors

app = FastAPI(
    title=settings.app_name,
    debug=settings.debug
)

app.include_router(doctors.router)


@app.get("/")
def home():
    return {"message": "Welcome to MediSlot"}


@app.get("/health")
def health_check():
    return {"status": "ok"}