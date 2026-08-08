from pydantic import BaseModel
from typing import List
from uuid import UUID

class ColumnProfile(BaseModel):
    name: str
    infered_type: str
    null_count: int


class Dataset(BaseModel):
    dataset_name: str
    dataset_id: UUID
    data: List[ColumnProfile]
