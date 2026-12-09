from unittest.mock import AsyncMock

from fastapi.testclient import TestClient

from app.api.v1.health import ping_mongodb
from app.main import app

client = TestClient(app)


def test_mongodb_readiness_success(monkeypatch):
  monkeypatch.setattr(
    "app.api.v1.health.ping_mongodb",
    AsyncMock(return_value=None)
  )

  response = client.get("/api/v1/health/ready")

  assert response.status_code == 200
  assert response.json()["status"] == "ready"


def test_mongodb_readiness_failure(monkeypatch):
    monkeypatch.setattr(
        "app.api.v1.health.ping_mongodb",
        AsyncMock(side_effect=Exception("MongoDB unavailable")),
    )

    response = client.get("/api/v1/health/ready")

    assert response.status_code == 503
    assert response.json()["status"] == "not_ready"
    assert response.json()["checks"]["mongodb"] == "unavailable"
