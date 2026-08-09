from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class ColumnProfile(BaseModel):
    name: str
    inferred_type: str
    null_count: int


class DatasetProfile(BaseModel):
    name: str
    id: UUID
    rows:int
    cols:int
    created_timestamp: datetime
    duplicate_row_count:int
    null_row_count:int
    columns: list[ColumnProfile]
    
