from fastapi import FastAPI

from app.db import Base, engine

app = FastAPI(title="Alerting & Notification Platform", version="0.1.0")


@app.on_event("startup")
def on_startup():
    # Ensure tables exist (models will be imported later as they are implemented)
    Base.metadata.create_all(bind=engine)


@app.get("/healthz")
def healthcheck():
    return {"status": "ok"}
