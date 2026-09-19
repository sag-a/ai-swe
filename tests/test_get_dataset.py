
from uuid import uuid4

import pandas as pd
from fastapi.testclient import TestClient

from app.main import create_app

client = TestClient(create_app())

def test_get_dataset():
    payload = pd.DataFrame({
        "amount":  [10, 20, 20, None],
        "code":    ["1", "2", "2", "3"],      # numbers as text
        "name":    ["foo ", "bar", "bar", "baz"],  # trailing space
        "notes":   [None, None, None, None],  # fully empty
        })   
    csv_bytes = payload.to_csv(index=False).encode()
    response = client.post(
        "/datasets/upload",
        files={"file": ("get.csv", csv_bytes, "text/csv")},
    )
    assert response.status_code == 201
    body = response.json()
    dataset_id = body["dataset_id"]

    response = client.get(
        f"datasets/{dataset_id}/profile"
    )
    assert response.status_code == 200

    profile = response.json()
    assert profile["rows"] == 4
    assert profile["cols"] == 4
    assert len(profile["columns"]) == 4

    by_name = {c["column_name"]: c for c in profile["columns"]}
    # CSV carries no types: the string-ness does not survive to_csv/read_csv
    # so the field "code":    ["1", "2", "2", "3"], will be parsed as int
    assert not by_name["code"]["looks_numeric_but_is_text"]
    assert by_name["notes"]["is_empty"]


def test_get_dataset_with_random_uuid():
    
    response = client.get(f"/datasets/{uuid4()}/profile")
    assert response.status_code == 404

