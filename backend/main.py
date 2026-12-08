from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Nocturna Shop")


class HealthResponse(BaseModel):
    status: Literal["ok"] = "ok"


@app.get("/api/health")
def health() -> HealthResponse:
    return HealthResponse()
