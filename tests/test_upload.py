def test_upload_valid_csv(test_client):
    csv_data = """name,department,salary,hire_date,status,email
Alice,Engineering,70000,2024-01-15,active,alice@example.com
Bob,HR,55000,2023-06-10,active,bob@example.com
"""

    response = test_client.post(
        "/data/upload",
        files={
            "file": (
                "employees.csv",
                csv_data,
                "text/csv",
            )
        },
    )

    assert response.status_code == 200

    body = response.json()

    assert body["message"] == "Upload successful"
    assert body["records_inserted"] == 2


def test_upload_non_csv_file(test_client):
    response = test_client.post(
        "/data/upload",
        files={
            "file": (
                "employees.txt",
                "This is not a CSV file",
                "text/plain",
            )
        },
    )

    assert response.status_code == 400

    assert response.json()["detail"] == "Only CSV files are allowed"


def test_upload_without_file(test_client):
    response = test_client.post(
        "/data/upload"
    )

    assert response.status_code == 422