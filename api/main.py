from datetime import datetime, timezone

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="test-4 REST API", version="1.0.0")


class HealthResponse(BaseModel):
    status: str


class TimeResponse(BaseModel):
    utc: str


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok")


@app.get("/time", response_model=TimeResponse)
def get_time() -> TimeResponse:
    return TimeResponse(utc=datetime.now(timezone.utc).isoformat())
