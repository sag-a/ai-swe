from functools import lru_cache
from uuid import UUID

from app.core.dataset import Dataset
from app.core.exceptions import DatasetNotFoundError


class Memory:
    
    def __init__(self) -> None:
        self.data: dict[UUID, Dataset] = {}

    def save(self, dataset: Dataset) -> None:
        self.data[dataset.id] = dataset


    def get(self, dataset_id: UUID) -> Dataset:
        if dataset_id not in self.data:
            raise DatasetNotFoundError
        return self.data[dataset_id]

    def exists(self, dataset_id: UUID) -> bool:
        return dataset_id in self.data
    
@lru_cache
def get_memory() -> Memory:
    return Memory()