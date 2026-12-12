from fastapi.testclient import TestClient

import app.main as main_module
from app.main import app

client = TestClient(app)


def test_health_returns_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_health_db_when_database_is_up(monkeypatch):
    monkeypatch.setattr(main_module, "check_connection", lambda: True)
    response = client.get("/health/db")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "connected"}


def test_health_db_when_database_is_down(monkeypatch):
    def broken():
        raise RuntimeError("connection refused")

    monkeypatch.setattr(main_module, "check_connection", broken)
    response = client.get("/health/db")
    assert response.status_code == 503