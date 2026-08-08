from pydantic import BaseModel
from typing import List
from uuid import UUID
from datetime import datetime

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
    
