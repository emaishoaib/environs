from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routes import health

STATIC_DIRECTORY = Path(__file__).parent / "static"

app = FastAPI(title="Environs")
app.include_router(health.router)
app.mount("/", StaticFiles(directory=STATIC_DIRECTORY, html=True), name="static")
