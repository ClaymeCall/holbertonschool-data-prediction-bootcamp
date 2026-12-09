import math

import joblib
import pandas as pd
import pytest
from fastapi.testclient import TestClient

from backend.main import ATTRACTIONS, MODEL_PATH, app

VALID = {"day_of_week": "Saturday", "hour": 14, "weather": "Sunny", "is_school_holiday": 1}


@pytest.fixture(scope="module")
def client():
    # The context manager runs the app's startup, so the model artifact is loaded.
    with TestClient(app) as c:
        yield c


@pytest.fixture(scope="module")
def artifact():
    return joblib.load(MODEL_PATH)  # only load files you trust


def test_health_ok(client, artifact):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok", "model_version": artifact["model_version"]}


def test_predict_valid_request(client, artifact):
    r = client.post("/predict", json=VALID)
    assert r.status_code == 200
    body = r.json()
    assert set(body) == {"predictions", "model_name", "model_version"}
    assert body["model_name"] == artifact["model_name"]
    assert body["model_version"] == artifact["model_version"]

    preds = {p["attraction_id"]: p for p in body["predictions"]}
    assert set(preds) == set(ATTRACTIONS)
    for p in body["predictions"]:
        assert set(p) == {"attraction_id", "predicted_wait_time"}
        assert math.isfinite(p["predicted_wait_time"]) and p["predicted_wait_time"] >= 0

    # Same numbers as the real pipeline called directly on the raw features.
    X = pd.DataFrame([{"attraction_id": a, **VALID} for a in ATTRACTIONS])[artifact["feature_columns"]]
    expected = artifact["pipeline"].predict(X)
    for a, e in zip(ATTRACTIONS, expected):
        assert preds[a]["predicted_wait_time"] == pytest.approx(max(0.0, float(e)))


@pytest.mark.parametrize(
    "payload",
    [
        {**VALID, "hour": 99},
        {**VALID, "hour": 8},
        {**VALID, "weather": "Snowy"},
        {**VALID, "day_of_week": "Funday"},
        {**VALID, "is_school_holiday": 2},
        {**VALID, "unexpected": 1},
        {k: v for k, v in VALID.items() if k != "day_of_week"},
    ],
)
def test_predict_rejects_invalid_input(client, payload):
    assert client.post("/predict", json=payload).status_code == 422
