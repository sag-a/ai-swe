from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from pandas import DataFrame
from pydantic import BaseModel


class ColumnProfile(BaseModel):
    column_name: str
    inferred_type: str
    null_count: int
    null_percentage: float
    distinct_count: int
    sample_values: list[str]
    min_value: float | None = None
    max_value: float | None = None
    mean_value: float | None = None
    is_empty: bool
    has_whitespace_values: bool
    looks_numeric_but_is_text: bool


class DatasetProfile(BaseModel):
    rows: int
    cols: int
    duplicate_row_count: int
    null_row_count: int
    columns: list[ColumnProfile]

@dataclass
class Dataset:                        
    id: UUID
    df: DataFrame
    profile: DatasetProfile
    created_timestamp: datetime
    name: str
    content_hash: str


