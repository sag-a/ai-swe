
import pandas as pd
from fastapi.testclient import TestClient

from app import utils
from app.main import create_app

payload = pd.DataFrame({
    "amount":  [10, 20, 20, None],
    "code":    ["1", "2", "2", "3"],      # numbers as text
    "name":    ["foo ", "bar", "bar", "baz"],  # trailing space
    "notes":   [None, None, None, None],  # fully empty
    })   
client = TestClient(create_app())
csv_bytes = payload.to_csv(index=False).encode()

def test_upload_happy_path():

    response = client.post(
        "/datasets/upload",
        files={"file": ("sales.csv", csv_bytes, "text/csv")},
    )
    assert response.status_code == 201
    body = response.json()
    first_id = body["dataset_id"]
    assert first_id
    assert body["row_count"] == 4
    assert body["column_count"] == 4

def test_upload_second_item():
    response = client.post(
        "/datasets/upload",
        files={"file": ("sales1.csv", csv_bytes)},
    )

    response2 = client.post(
        "/datasets/upload",
        files={"file": ("sales2.csv", csv_bytes)},
    )
    body = response.json()
    first_id = body["dataset_id"]
    body2 = response2.json()
    second_id = body2["dataset_id"]
    assert first_id != second_id



def test_upload_file_type():
    response = client.post(
            "/datasets/upload",
            files={"file": ("sales2.text", csv_bytes)},
        )
    assert response.status_code == 415

    response = client.post(
            "/datasets/upload",
            files={"file": ("sales3.obj", csv_bytes)},
        )
    assert response.status_code == 415

def test_upload_duplicate_file():
    response = client.post(
                    "/datasets/upload",
                    files={"file": ("sales1.csv", csv_bytes, "text/plain")},
                )
    response = client.post(
                        "/datasets/upload",
                        files={"file": ("sales1.csv", csv_bytes, "text/plain")},
                    )
    assert response.status_code == 409 

def test_upload_multiple_files():

    files={"file": ("empty.csv", b"", "text/csv")}
    response = client.post(
                            "/datasets/upload",
                            files=files,
                        )
    assert response.status_code == 400


def test_size_limit(monkeypatch):
    
    from app.core.config import Settings
    from app.services import dataset_validation
    monkeypatch.setattr(utils, "settings", Settings(max_allowed_file_size_bytes=19))

    
    monkeypatch.setattr(
    dataset_validation, "settings", Settings(max_allowed_file_size_bytes=19)
    )

    response = client.post(
            "/datasets/upload",
            files={"file": ("sales.csv", csv_bytes, "text/csv")},
        )
    assert response.status_code == 413
    # no monkey patch variant
    # old = dataset_validation.settings.max_allowed_file_size_bytes
    # dataset_validation.settings.max_allowed_file_size_bytes = 10
    # try:
    #     response = client.post(
    #             "/datasets/upload",
    #             files={"file": ("sales.csv", csv_bytes, "text/csv")},
    #         )
    #     assert response.status_code == 413
    # finally:
    #     dataset_validation.settings.max_allowed_file_size_bytes = old

    # monkeypatch.setattr(
    # dataset_validation, "settings", Settings(max_allowed_file_size_bytes=19)
    # )



def test_bad_upload():
    payload = b"\xff\xfe\x00\x01\x02"
    response = client.post(
           "/datasets/upload",
            files={"file": ("bad.csv", payload)},
        )
    assert response.status_code == 415
