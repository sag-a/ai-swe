from uuid import UUID

from pydantic import BaseModel


class DatasetSummary(BaseModel):
    name: str
    id: UUID
    rows: int
    cols: int


class DatasetListResponse(BaseModel):
    items: list[DatasetSummary]
    total: int




