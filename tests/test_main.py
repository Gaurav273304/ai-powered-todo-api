from fastapi.testclient import TestClient  # http requests simulate karenge

from main import app

client = TestClient(app)


def test_root():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": f"Welcome to TaskMind API",
        "docs": "/docs",
    }


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()

    assert data["status"] == "healthy"
    assert data["service"] == app.title
    assert data["version"] == app.version


def test_endpoint_not_found():
    response = client.get("/random")
    assert response.status_code == 404

    data = response.json()
    assert data["detail"] == "Not Found"


def test_method_not_allowed():
    response = client.post("/health")
    assert response.status_code == 405
    data = response.json()
    assert data["detail"] == "Method Not Allowed"
    headers = response.headers
    assert headers["allow"] == "GET"
