from io import BytesIO


def test_upload_invalid_file(test_client):
    response = test_client.post(
        "/data/upload",
        files={
            "file": (
                "sample.txt",
                BytesIO(b"hello"),
                "text/plain",
            )
        },
    )

    assert response.status_code == 400

from io import BytesIO


def test_upload_csv(test_client):

    csv_data = (
        "name,department,salary,hire_date,status,email\n"
        "Alice,IT,70000,2026-01-01,Active,alice@test.com"
    )

    response = test_client.post(
        "/data/upload",
        files={
            "file": (
                "employees.csv",
                BytesIO(csv_data.encode()),
                "text/csv",
            )
        },
    )

    assert response.status_code == 200    