from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, UploadFile

from app.core.exceptions import (
    DatasetError,
    DatasetNotFoundError,
    DuplicateDatasetError,
    EmptyDatasetError,
    FileTooLargeError,
    UnparseableDatasetException,
)
from app.repositories.datarepository import DatasetRepository
from app.repositories.repo import get_repo
from app.schemas.response import UploadResponse
from app.services.create_dataset import create_dataset, update_dataset
from app.utils import validate_file
router = APIRouter(tags=["dataset upload"])

@router.post("/datasets/upload", status_code=201, response_model=UploadResponse)
async def upload_dataset(file: UploadFile, repo: Annotated[DatasetRepository, Depends(get_repo)]) -> UploadResponse:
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
        if not file.filename:
            raise HTTPException(400, "Missing filename")
        validate_file(file_name=file.filename, file_size=len(file_bytes))
        dataset = await create_dataset(file_bytes=file_bytes, name=file.filename, repo=repo)
        response = UploadResponse(
            column_count= dataset.profile.cols,
            dataset_id= dataset.id,
            original_dataset_name=dataset.name,
            row_count=dataset.profile.rows
            )
    except AttributeError as ex:
        raise HTTPException(500, "Unable to process the dataset") from ex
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


@router.put("/datasets/{dataset_id}/update", status_code=200, response_model= UploadResponse)
async def put_dataset(file: UploadFile, dataset_id: UUID, repo: Annotated[DatasetRepository, Depends(get_repo)]) -> UploadResponse:
    """
    Basically upload and then delete as the id is created based on the contents plus the name of the file
    """
    try:
        file_bytes = await file.read()
        if not file.filename:
            raise HTTPException(400, "Missing filename")
        validate_file(file_name=file.filename, file_size=len(file_bytes))
        dataset = await update_dataset(dataset_id=dataset_id, file_bytes=file_bytes, name=file.filename, repo=repo)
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
    except DatasetNotFoundError as ex:
        raise HTTPException(404, "Dataset not found") from ex
    except DatasetError as ex:
        raise HTTPException(500, "Unable to process the dataset") from ex
    return response