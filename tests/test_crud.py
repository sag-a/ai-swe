import pandas as pd
from fastapi.testclient import TestClient

# from pytest import MonkeyPatch
from app.main import create_app

payload = pd.DataFrame({
    "amount":  [10, 20, 20, None],
    "code":    ["1", "2", "2", "3"],      # numbers as text
    "name":    ["foo ", "bar", "bar", "baz"],  # trailing space
    "notes":   [None, None, None, None],  # fully empty
    })   
client = TestClient(create_app())
csv_bytes = payload.to_csv(index=False).encode()



def test_crud():
    response = client.post(
        "datasets/upload",
        files={"file": ("sales.csv", csv_bytes, "text/csv")}
    )
    assert response.status_code == 201
    body = response.json()
    first_dataset_id = body["dataset_id"]
    response2 = client.put(
        f"datasets/{first_dataset_id}/update",
        files={"file": ("sales2.csv", csv_bytes, "text/csv")}
    )
    body2 = response2.json()
    second_dataset_id = body2["dataset_id"]
    assert response2.status_code == 200

    response = client.get(
        "datasets/"
    )
    assert response.status_code == 200

    response = client.delete(
        f"datasets/{second_dataset_id}/delete",
    )
    assert response.status_code == 200
    response = client.delete(
        f"datasets/{second_dataset_id}/delete",
    )
    assert response.status_code == 404
