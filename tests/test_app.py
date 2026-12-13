import fakeredis
import pytest
from src import app as app_module


@pytest.fixture
def client(monkeypatch):
    fake_server = fakeredis.FakeRedis(decode_responses=True)
    monkeypatch.setattr(app_module, "r", fake_server)
    app_module.app.config["TESTING"] = True
    with app_module.app.test_client() as test_client:
        yield test_client


def test_index_returns_service_info(client):
    resp = client.get("/")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["service"] == "sentra-digital-batam"
    assert data["status"] == "running"


def test_health_ok_when_redis_connected(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok", "redis": "connected"}


def test_kunjungan_increments_counter(client):
    r1 = client.get("/kunjungan").get_json()["kunjungan"]
    r2 = client.get("/kunjungan").get_json()["kunjungan"]
    assert r1 == 1
    assert r2 == 2
