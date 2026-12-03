
def test_health_endpoint_returns_200(client):
    response = client.get("/health")

    assert response.status_code == 200


def test_health_endpoint_returns_healthy_status(client):
    response = client.get("/health")

    assert response.json()["status"] == "healthy"


def test_health_endpoint_returns_correct_message(client):
    response = client.get("/health")

    assert response.json()["message"] == "AI Hosting Support Assistant is running"


def test_health_endpoint_returns_json(client):
    response = client.get("/health")

    assert "application/json" in response.headers["content-type"]

def test_unknown_endpoint_returns_404(client):
    response = client.get("/invalid-endpoint")

    assert response.status_code == 404

    assert response.json() == {
        "detail": "Not Found"
    }
