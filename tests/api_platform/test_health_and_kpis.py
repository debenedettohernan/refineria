from fastapi.testclient import TestClient

from src.api_platform.app import app


def test_health_endpoint():
    c = TestClient(app)
    r = c.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_kpis_endpoint():
    c = TestClient(app)
    r = c.get("/kpis")
    assert r.status_code == 200
    body = r.json()
    assert "ibp_avg_min" in body
    assert "p1_last_24h" in body
