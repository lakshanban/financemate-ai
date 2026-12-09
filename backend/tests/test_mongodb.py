
from unittest.mock import AsyncMock

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_mongodb_readiness_success(monkeypatch):
    monkeypatch.setattr(
        "app.api.v1.health.ping_mongodb",
        AsyncMock(return_value=None),
    )

    monkeypatch.setattr(
        "app.api.v1.health.ping_qdrant",
        AsyncMock(return_value=None),
    )

    response = client.get("/api/v1/health/ready")

    assert response.status_code == 200
    assert response.json()["status"] == "ready"
    assert response.json()["checks"]["mongodb"] == "ok"
    assert response.json()["checks"]["qdrant"] == "ok"


def test_mongodb_readiness_failure(monkeypatch):
    monkeypatch.setattr(
        "app.api.v1.health.ping_mongodb",
        AsyncMock(side_effect=Exception("MongoDB unavailable")),
    )

    monkeypatch.setattr(
        "app.api.v1.health.ping_qdrant",
        AsyncMock(return_value=None),
    )

    response = client.get("/api/v1/health/ready")

    assert response.status_code == 503
    assert response.json()["status"] == "not_ready"
    assert response.json()["checks"]["mongodb"] == "unavailable"
    assert response.json()["checks"]["qdrant"] == "ok"


def test_qdrant_readiness_failure(monkeypatch):
    monkeypatch.setattr(
        "app.api.v1.health.ping_mongodb",
        AsyncMock(return_value=None),
    )

    monkeypatch.setattr(
        "app.api.v1.health.ping_qdrant",
        AsyncMock(side_effect=Exception("Qdrant unavailable")),
    )

    response = client.get("/api/v1/health/ready")

    assert response.status_code == 503
    assert response.json()["status"] == "not_ready"
    assert response.json()["checks"]["mongodb"] == "ok"
    assert response.json()["checks"]["qdrant"] == "unavailable"
