from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException

from app.core.dataset import DatasetProfile
from app.core.exceptions import DatasetError, DatasetNotFoundError
from app.repositories.data_engine import get_dataset
from app.repositories.memory import Memory, get_memory

router = APIRouter(tags=["get dataset"])



@router.get("/datasets/{dataset_id}/profile")

async def get_dataset_profile(dataset_id: UUID, repo: Annotated[Memory, Depends(get_memory)]) -> DatasetProfile:

    try:
        dataset = await get_dataset(dataset_id=dataset_id, repo=repo)
    except DatasetNotFoundError as ex:
        raise HTTPException(status_code=404, detail="Unknown dataset id") from ex
    except DatasetError as ex:
        raise HTTPException(500, "Unable to process the dataset") from ex
    
    return dataset.profile
    