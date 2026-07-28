def test_summary(test_client):
    response = test_client.get(
        "/analytics/summary"
    )

    assert response.status_code == 200

def test_trends(test_client):
    response = test_client.get(
        "/analytics/trends"
    )

    assert response.status_code == 200    