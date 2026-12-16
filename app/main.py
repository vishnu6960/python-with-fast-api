from fastapi import FastAPI
from app.database import engine, Base
from app import models
from app.routes import router

app = FastAPI(
    title="AI Notes Management API",
    description="Backend API for managing notes",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "AI Notes Management API is running"
    }