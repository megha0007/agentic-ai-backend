from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.statusf_code == 200
    assert response.json()["message"] == "Agentic AI Backend Running 🚀"


def test_run_agent():
    response = client.post("/agent/run", params={"task": "hello"})
    assert response.status_code == 200
    assert "result" in response.json()