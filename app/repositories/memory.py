from functools import lru_cache
from uuid import UUID

from app.core.dataset import Dataset
from app.core.exceptions import DatasetNotFoundError


class Memory:
    
    def __init__(self) -> None:
        self.data: dict[UUID, Dataset] = {}

    async def save(self, dataset: Dataset) -> None:
        self.data[dataset.id] = dataset


    async def get(self, dataset_id: UUID) -> Dataset:
        if dataset_id not in self.data:
            raise DatasetNotFoundError
        return self.data[dataset_id]

    async def exists(self, dataset_id: UUID) -> bool:
        return dataset_id in self.data

    async def get_all(self) -> dict:
        response = self.data.copy()
        return response

    async def delete(self, dataset_id: UUID) -> None:
        try:
            self.data.pop(dataset_id)
        except KeyError as ex:
            raise DatasetNotFoundError from ex
@lru_cache
def get_memory() -> Memory:
    return Memory()