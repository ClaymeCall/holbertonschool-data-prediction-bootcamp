import math
from datetime import datetime, timedelta, timezone

import joblib
import pandas as pd
import pytest
from fastapi.testclient import TestClient
from pymongo.errors import ServerSelectionTimeoutError

import backend.main as main
from backend.main import ATTRACTIONS, MODEL_PATH, app

VALID = {"day_of_week": "Saturday", "hour": 14, "weather": "Sunny", "is_school_holiday": 1}


class FakeLogs:
    """In-memory stand-in for prediction_logs: tests never touch the real collection."""

    def __init__(self):
        self.docs = []

    def insert_one(self, doc):
        self.docs.append(doc)


class BrokenLogs:
    def insert_one(self, doc):
        raise ServerSelectionTimeoutError("mongodb://secret-host:27017 is down")


@pytest.fixture(autouse=True)
def fake_logs(monkeypatch):
    logs = FakeLogs()
    monkeypatch.setattr(main, "logs_collection", logs)
    return logs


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


FORBIDDEN_KEYS = {"ip", "client_ip", "email", "name", "user_id", "geolocation", "authorization", "cookie", "headers"}


def test_valid_prediction_is_logged_once(client, fake_logs):
    body = client.post("/predict", json=VALID).json()
    assert len(fake_logs.docs) == 1
    doc = fake_logs.docs[0]
    assert set(doc) == {"input", "predictions", "model_name", "model_version", "timestamp_utc"}
    assert doc["input"] == VALID
    assert doc["predictions"] == body["predictions"]
    assert doc["model_name"] == body["model_name"] and doc["model_version"] == body["model_version"]
    ts = doc["timestamp_utc"]
    assert isinstance(ts, datetime) and ts.utcoffset() == timedelta(0)
    assert abs(datetime.now(timezone.utc) - ts) < timedelta(minutes=5)
    assert not FORBIDDEN_KEYS & set(doc)


def test_invalid_request_is_not_logged(client, fake_logs):
    assert client.post("/predict", json={**VALID, "hour": 99}).status_code == 422
    assert fake_logs.docs == []


def test_mongo_outage_returns_503_without_leaking(client, monkeypatch):
    monkeypatch.setattr(main, "logs_collection", BrokenLogs())
    r = client.post("/predict", json=VALID)
    assert r.status_code == 503
    assert "predictions" not in r.json()
    assert "secret-host" not in r.text


def preflight(client, origin):
    return client.options(
        "/predict",
        headers={
            "Origin": origin,
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "content-type",
        },
    )


def test_cors_allows_listed_origin_only(client):
    ok = preflight(client, "http://localhost:5173")
    assert ok.status_code == 200
    assert ok.headers["access-control-allow-origin"] == "http://localhost:5173"
    refused = preflight(client, "https://evil.example")
    assert "access-control-allow-origin" not in refused.headers
