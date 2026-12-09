"""Jurassic Wait API.

Minimal skeleton: model loading at startup, GET /health and MONGO_URI config.
TODO(learner): Task 4 POST /predict with the Pydantic contract, Task 5 logging
to MongoDB (prediction_logs) and the 503 behaviour.
"""
import os
from contextlib import asynccontextmanager
from pathlib import Path

import joblib
from fastapi import FastAPI
from fastapi.responses import JSONResponse

MODEL_PATH = Path(__file__).parent / "assets" / "jurassic_model.joblib"
# Read from the environment (never hard-code credentials); same variable locally and in Docker.
MONGO_URI = os.environ.get("MONGO_URI", "mongodb://127.0.0.1:27017")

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
