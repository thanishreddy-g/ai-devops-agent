
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert "Welcome" in response.json()["message"]


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_cpu_question():
    response = client.post(
        "/ask",
        json={"question": "My server CPU usage is 95%"}
    )

    assert response.status_code == 200
    assert "CPU" in response.json()["answer"]


def test_memory_question():
    response = client.post(
        "/ask",
        json={"question": "My server memory is high"}
    )

    assert response.status_code == 200
    assert "memory" in response.json()["answer"].lower()


def test_metrics():
    response = client.get("/metrics")
    assert response.status_code == 200
    assert "ai_agent_requests_total" in response.text

