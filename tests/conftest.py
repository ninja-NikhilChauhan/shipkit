"""Every test gets a fresh database holding the sample groceries from app/seed.py, at a fixed time."""
import pytest
from fastapi.testclient import TestClient

NOW = "2026-12-05 19:30:00"


@pytest.fixture(autouse=True)
def products(tmp_path, monkeypatch):
    """Point the app at a new database file, load the groceries, and return the product ids by name."""
    monkeypatch.setenv("SHIPKIT_DB", str(tmp_path / "test.db"))
    monkeypatch.setenv("SHIPKIT_NOW", NOW)
    monkeypatch.setenv("SHIPKIT_PAYMENT_KEY", "pay_test_key")
    from app.seed import seed
    return seed()


@pytest.fixture
def client():
    from app.main import app
    return TestClient(app)


@pytest.fixture
def other_client():
    """A second browser: a different shopper."""
    from app.main import app
    return TestClient(app)


def add(client, product_id, times=1):
    for _ in range(times):
        response = client.post("/cart/add", data={"product_id": product_id}, follow_redirects=False)
    return response
