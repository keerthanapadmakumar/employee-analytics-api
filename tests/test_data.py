def test_get_all_data(test_client):
    response = test_client.get("/data/")

    assert response.status_code == 200

    body = response.json()

    assert isinstance(body, list)


def test_get_data_with_pagination(test_client):
    response = test_client.get(
        "/data/",
        params={
            "page": 1,
            "per_page": 2,
        },
    )

    assert response.status_code == 200

    body = response.json()

    assert isinstance(body, list)
    assert len(body) <= 2


def test_get_data_by_department(test_client):
    response = test_client.get(
        "/data/",
        params={
            "department": "Engineering",
        },
    )

    assert response.status_code == 200

    body = response.json()

    assert isinstance(body, list)

    for employee in body:
        assert employee["department"] == "Engineering"


def test_get_employee_not_found(test_client):
    response = test_client.get(
        "/data/99999"
    )

    assert response.status_code == 404

    assert response.json()["detail"] == "Employee not found"