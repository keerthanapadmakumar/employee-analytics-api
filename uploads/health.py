def test_root(test_client):
    response = test_client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "Employee Analytics API is running!"


def test_health(test_client):
    response = test_client.get("/health")

    assert response.status_code == 200

    body = response.json()

    assert "database" in body
    assert "redis" in body