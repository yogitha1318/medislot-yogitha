from fastapi import FastAPI
from app.core.config import settings

from fastapi.middleware.cors import CORSMiddleware

from app.routers import doctors
from app.routers import auth
from app.routers import slots, appointments

app = FastAPI(
    title=settings.app_name,
    debug=settings.debug
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(doctors.router)
app.include_router(slots.router)
app.include_router(appointments.router)



@app.get("/")
def home():
    return {"message": "Welcome to MediSlot"}


@app.get("/health")
def health_check():
    return {"status": "ok"}