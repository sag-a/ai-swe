from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException

from app.core.dataset import DatasetProfile
from app.core.exceptions import DatasetError, DatasetNotFoundError
from app.repositories.data_engine_legacy import (
    delete_dataset_uuid,
    get_dataset,
    list_all_datasets,
)
from app.repositories.repo import get_repo
from app.schemas.list_response import DatasetListResponse, DatasetSummary
from app.repositories.datarepository import DatasetRepository


router = APIRouter(tags=["get dataset"])


@router.get("/datasets/{dataset_id}/profile", response_model=DatasetProfile, status_code=200)
async def get_dataset_profile(dataset_id: UUID, repo: Annotated[DatasetRepository, Depends(get_repo)]) -> DatasetProfile:
    try:
        dataset = await get_dataset(dataset_id=dataset_id, repo=repo)
    except DatasetNotFoundError as ex:
        raise HTTPException(status_code=404, detail="Unknown dataset id") from ex
    except DatasetError as ex:
        raise HTTPException(500, "Unable to process the dataset") from ex
    
    return dataset.profile

@router.get("/datasets", response_model=DatasetListResponse, status_code=200)
async def list_datasets(repo: Annotated[DatasetRepository, Depends(get_repo)]) -> DatasetListResponse:
    datasets = await list_all_datasets(repo)
    summaries = []
    for data_object in datasets.values():
        summaries.append(DatasetSummary(
            name= data_object.name,
            id= data_object.id,
            rows= data_object.profile.rows,
            cols= data_object.profile.cols
        )
        )
    return DatasetListResponse(items=summaries, total= len(summaries))

@router.delete("/datasets/{dataset_id}/delete", status_code=200)
async def delete_dataset(dataset_id: UUID, repo: Annotated[DatasetRepository, Depends(get_repo)]) -> None:
    try:
        await delete_dataset_uuid(dataset_id=dataset_id, repo=repo)
    except DatasetNotFoundError as ex:
        raise HTTPException(status_code=404, detail="Unknown dataset id") from ex
    except DatasetError as ex:
        raise HTTPException(500, "Unable to process the dataset") from ex
    