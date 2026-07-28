def test_get_data(test_client):
    response = test_client.get("/data")

    assert response.status_code == 200

def test_pagination(test_client):
    response = test_client.get(
        "/data?page=1&per_page=5"
    )

    assert response.status_code == 200    

def test_department_filter(test_client):
    response = test_client.get(
        "/data?department=IT"
    )

    assert response.status_code == 200    

def test_status_filter(test_client):
    response = test_client.get(
        "/data?status=Active"
    )

    assert response.status_code == 200  

def test_employee_not_found(test_client):
    response = test_client.get("/data/999999")

    assert response.status_code == 404
      