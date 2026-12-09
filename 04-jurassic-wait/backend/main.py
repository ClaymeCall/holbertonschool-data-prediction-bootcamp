"""Jurassic Wait API.

Minimal skeleton: model loading at startup, GET /health and MONGO_URI config.
TODO(learner): Task 4 POST /predict with the Pydantic contract, Task 5 logging
to MongoDB (prediction_logs) and the 503 behaviour.
"""
import os
from contextlib import asynccontextmanager
from pathlib import Path

from typing import Literal

import joblib
import pandas as pd
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field

MODEL_PATH = Path(__file__).parent / "assets" / "jurassic_model.joblib"
# Read from the environment (never hard-code credentials); same variable locally and in Docker.
MONGO_URI = os.environ.get("MONGO_URI", "mongodb://127.0.0.1:27017")

ATTRACTIONS = ["t_rex_escape", "raptor_river", "jurassic_safari"]

artifact = None  # dict: pipeline, feature_columns, model_name, model_version


@asynccontextmanager
async def lifespan(app: FastAPI):
    global artifact
    try:
        artifact = joblib.load(MODEL_PATH)  # only load files you trust
    except Exception:
        artifact = None  # /health will report the model as unavailable
    yield


app = FastAPI(title="Jurassic Wait API", lifespan=lifespan)


@app.get("/health")
def health():
    if artifact is None:
        return JSONResponse(status_code=503, content={"status": "unavailable"})
    return {"status": "ok", "model_version": artifact["model_version"]}


class PredictRequest(BaseModel):
    """Input contract: the four common visit conditions, nothing else (else 422)."""

    model_config = ConfigDict(extra="forbid")

    day_of_week: Literal["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    hour: int = Field(ge=9, le=20)
    weather: Literal["Sunny", "Cloudy", "Rainy", "Storm"]
    is_school_holiday: Literal[0, 1]


@app.post("/predict")
def predict(req: PredictRequest):
    if artifact is None:
        return JSONResponse(status_code=503, content={"detail": "Model unavailable"})
    # One row per attraction, raw features in the exact training order; the saved
    # pipeline does the encoding.
    rows = [{"attraction_id": a, **req.model_dump()} for a in ATTRACTIONS]
    X = pd.DataFrame(rows)[artifact["feature_columns"]]
    preds = artifact["pipeline"].predict(X)
    return {
        "predictions": [
            {"attraction_id": a, "predicted_wait_time": max(0.0, float(p))}
            for a, p in zip(ATTRACTIONS, preds)
        ],
        "model_name": artifact["model_name"],
        "model_version": artifact["model_version"],
    }
