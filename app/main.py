from fastapi import FastAPI

from app.db.base import Base
from app.db.engine import engine
from app.models import Client, Driver, Trip, Vehicle  # noqa: F401
from app.routers.api import router

app = FastAPI(
    title="ИСУГ ТрансЛогистик",
    description="API управления рейсами. Криворотов М.В., ПИ-123.",
    version="1.0.0",
)


@app.on_event("startup")
def create_tables():
    Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"service": "ИСУГ ТрансЛогистик", "docs": "/docs"}


app.include_router(router)
