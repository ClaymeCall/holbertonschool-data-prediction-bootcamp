"""Jurassic Wait API.

Model loaded at startup, GET /health, POST /predict (Pydantic contract), and one
log document per successful prediction in jurassic_park.prediction_logs.
"""
import logging
import os
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Literal

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field
from pymongo import MongoClient
from pymongo.errors import PyMongoError

logger = logging.getLogger("jurassic.api")

MODEL_PATH = Path(__file__).parent / "assets" / "jurassic_model.joblib"
# Read from the environment (never hard-code credentials); same variable locally and in Docker.
MONGO_URI = os.environ.get("MONGO_URI", "mongodb://127.0.0.1:27017")

# One client for the whole process (connection pool, created lazily); a short selection
# timeout makes a MongoDB outage fail fast instead of hanging the request.
mongo_client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=2000)
logs_collection = mongo_client["jurassic_park"]["prediction_logs"]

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

# CORS: only the listed browser origins (Vite dev server, Nginx front), never "*". Through the
# Vite/Nginx /api proxy requests are same-origin; this covers a frontend calling the API directly.
CORS_ORIGINS = [
    o.strip()
    for o in os.environ.get(
        "CORS_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173,http://localhost:8080,http://127.0.0.1:8080",
    ).split(",")
    if o.strip()
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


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
    response = {
        "predictions": [
            {"attraction_id": a, "predicted_wait_time": max(0.0, float(p))}
            for a, p in zip(ATTRACTIONS, preds)
        ],
        "model_name": artifact["model_name"],
        "model_version": artifact["model_version"],
    }
    # Only successful predictions are logged (422 never reaches this point). The document
    # holds the conditions and the estimates, nothing identifying the visitor.
    doc = {
        "input": req.model_dump(),
        "predictions": response["predictions"],
        "model_name": response["model_name"],
        "model_version": response["model_version"],
        "timestamp_utc": datetime.now(timezone.utc),  # stored as a BSON UTC date
    }
    try:
        logs_collection.insert_one(doc)
    except PyMongoError:
        # Technical detail stays server-side; the client never sees the URI or the error text.
        logger.exception("prediction log write failed")
        raise HTTPException(status_code=503, detail="Logging service unavailable, please retry.")
    return response
