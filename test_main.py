from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_returns_welcome_message() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to the DevOps CI/CD Demo API"


def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "service": "devops-cicd-demo-api",
    }


def test_add_numbers() -> None:
    response = client.post(
        "/calculate/add",
        json={"first_number": 12, "second_number": 8},
    )
    assert response.status_code == 200
    assert response.json()["result"] == 20


def test_add_numbers_rejects_invalid_payload() -> None:
    response = client.post(
        "/calculate/add",
        json={"first_number": "not-a-number", "second_number": 8},
    )
    assert response.status_code == 422
