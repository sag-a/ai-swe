from uuid import UUID

import pandas as pd

from app.repositories.data_engine_legacy import (
    generate_content_hash,
    generate_dataset_id,
)
from app.services.profiling_service import profiling_service


def test_generate_hash():
    payload = b"name,amount,pragmata\n123,1aqsda\n"
    assert isinstance(generate_content_hash(payload), str)
    assert generate_content_hash(payload) == generate_content_hash(payload)
    assert generate_content_hash(payload) != generate_content_hash(payload + b"asdas")
    

def test_generate_dataset_id():
    payload1 = "a"
    payload2 = "b"
    result = generate_dataset_id(payload1,payload2)
    assert isinstance(result, UUID)
    assert generate_dataset_id(payload1,payload2) == generate_dataset_id(payload1,payload2)
    result2 = generate_dataset_id(payload1,payload1)
    assert result != result2
    assert generate_dataset_id("a.csv", payload1) != generate_dataset_id("b.csv", payload1)
    assert generate_dataset_id("ab", "c") != generate_dataset_id("a", "bc")


def test_profiling():
    messy_df = pd.DataFrame({
    "amount":  [10, 20, 20, None],
    "code":    ["1", "2", "2", "3"],      # numbers as text
    "name":    ["foo ", "bar", "bar", "baz"],  # trailing space
    "notes":   [None, None, None, None],  # fully empty
    })

    result = profiling_service(messy_df)
    result_columns = {c.column_name: c for c in result.columns}
    assert result_columns["amount"].max_value == 20
    assert result_columns["amount"].min_value == 10
    assert int(result_columns["amount"].mean_value) == 16
    assert result_columns["amount"].distinct_count == 2 # doesnt count null
    assert len(result_columns["amount"].sample_values) == 3
    assert not result_columns["amount"].is_empty
    assert result_columns["amount"].null_count == 1
    assert result_columns["amount"].null_percentage == 25.0
    assert not result_columns["amount"].has_whitespace_values
    assert not result_columns["amount"].looks_numeric_but_is_text
    assert result_columns["code"].looks_numeric_but_is_text
    assert result_columns["notes"].is_empty
    assert result_columns["name"].has_whitespace_values

    assert result.cols == 4
    assert result.rows == 4
    assert result.duplicate_row_count == 1
    assert result.null_row_count == 4

