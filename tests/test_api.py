import os
from fastapi.testclient import TestClient

# ensure MindIEClient runs in mock mode for tests
os.environ["MOCK_MINDIE"] = "1"

from app.main import app
from app.config import get_settings
get_settings.cache_clear()

client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_chat():
    r = client.post("/chat", json={"prompt": "hello"})
    assert r.status_code == 200
    data = r.json()
    assert "[MOCK@MindIE]" in data["response"]
