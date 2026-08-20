from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, UploadFile

from app.core.exceptions import (
    DatasetError,
    DuplicateDatasetError,
    EmptyDatasetError,
    FileTooLargeError,
    UnparseableDatasetException,
)
from app.repositories.data_engine import ensure_not_duplicate, save_dataset
from app.repositories.memory import Memory, get_memory
from app.schemas.response import UploadResponse
from app.services.dataset_ingestion import ingest_dataset
from app.services.dataset_validation import validation_pipeline

router = APIRouter(tags=["dataset upload"])

@router.post("/datasets/upload", status_code=201, response_model=UploadResponse)
async def upload_dataset(file: UploadFile, repo: Annotated[Memory, Depends(get_memory)]) -> UploadResponse:
    """
    Upload dataset function. Takes in the file from the request, 
    Runs a rough validation, and returns an Upload Response object.

        Args:
            file: UploadFile = fastapis uploaded file
        Returns:
            UploadedReponse = object
    """
    try:
        file_bytes = await file.read()
        validation_pipeline(file_name=file.filename, file_size=len(file_bytes))
        if not file.filename:
            raise HTTPException(400, "Missing filename")
        dataset_name = file.filename
        dataset = ingest_dataset(file_bytes=file_bytes, dataset_name=dataset_name)
        await ensure_not_duplicate(dataset_id=dataset.id, repo=repo)
        await save_dataset(dataset=dataset, repo=repo)
        response = UploadResponse(
            column_count= dataset.profile.cols,
            dataset_id= dataset.id,
            original_dataset_name=dataset.name,
            row_count=dataset.profile.rows
            )
    except DuplicateDatasetError as ex:
        raise HTTPException(409, "Duplicate dataset") from ex
    except FileTooLargeError as ex:
        raise HTTPException(413, "File exceeds the maximum allowed size") from ex
    except UnparseableDatasetException as ex:
        raise HTTPException(415, "Unsupported file") from ex
    except EmptyDatasetError as ex:
        raise HTTPException(400, "Empty dataset") from ex
    except DatasetError as ex:
        raise HTTPException(500, "Unable to process the dataset") from ex
    return response


