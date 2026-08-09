from fastapi import APIRouter, HTTPException, UploadFile

from app.core.config import get_settings
from app.core.exceptions import (
    DatasetError,
    EmptyDatasetError,
    FileTooLargeError,
    UnparseableDatasetException,
)
from app.repositories.save_dataset import save_dataset
from app.schemas.response import UploadResponse
from app.services.dataset_validation import parse_csv, validate_file

router = APIRouter(tags=["dataset upload"])
settings = get_settings()

@router.post("/datasets/upload", status_code=201, response_model=UploadResponse)
async def upload_dataset(file: UploadFile):
    """
    Upload dataset function. Takes in the file from the request, 
    Runs a rough validation, and returns an Upload Response object.

        Args:
            file: UploadFile = fastapis uploaded file
        Returns:
            UploadedReponse = object
    """
    try:
        await validate_file(file_name=file.filename, file_size=file.size)
    except UnparseableDatasetException as ex:
            raise HTTPException(status_code=415, detail="Unsupported file") from ex
    except EmptyDatasetError as ex:
         raise HTTPException(status_code=400, detail="Empty dataset") from ex
    except FileTooLargeError as ex:
         raise HTTPException(status_code=413, detail="File exceeds 4 Gb") from ex
    except DatasetError as ex:
         raise HTTPException(status_code=422, detail="Dataset error") from ex 
    
    try:
        file_bytes = await file.read()
        df = await parse_csv(file=file_bytes)
    except UnparseableDatasetException as ex:
            raise HTTPException(status_code=415, detail="Unsupported file") from ex
    except EmptyDatasetError as ex:
        raise HTTPException(status_code=411, detail="Empty dataset") from ex
    except DatasetError as ex:
        raise HTTPException(status_code=422, detail="Unable to parse the dataset") from ex
    try:
        response = UploadResponse(
            column_count= len(df.columns),
            dataset_id= await save_dataset(df),
            original_dataset_name=file.filename,
            row_count=len(df)
            )
    except DatasetError as ex:
        raise HTTPException(status_code=500, detail="unable to save the dataset") from ex

    return response


