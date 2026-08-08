from pydantic import BaseModel
from uuid import UUID



class UploadResponse(BaseModel):
    original_dataset_name: str
    dataset_id: UUID
    row_count:int 
    column_count:int