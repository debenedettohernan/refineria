from fastapi.testclient import TestClient

from src.api_platform.app import app


def test_health_endpoint():
    c = TestClient(app)
    r = c.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"
