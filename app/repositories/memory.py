from functools import lru_cache
from uuid import UUID, uuid4

from pandas import DataFrame

from app.core.exceptions import DatasetNotFoundError, DuplicateDatasetError


class Memory:
    
    def __init__(self) -> None:
        self.data: dict[UUID, DataFrame] = {}
        self.hashes: dict[str, UUID] = {}
    
    def save(self, df: DataFrame, content_hash: str) -> UUID:
        if content_hash in self.hashes:
            raise DuplicateDatasetError("Duplicate dataset")
        dataset_id = uuid4()
        self.data[dataset_id] = df
        self.hashes[content_hash] = dataset_id
        return dataset_id


    def get(self, dataset_id: UUID) -> DataFrame:
        if dataset_id in self.data:
            try:
                return self.data.get(dataset_id)
            except AttributeError as ex:
                raise DatasetNotFoundError from ex
        else:
            raise DatasetNotFoundError
@lru_cache
def get_memory() -> Memory:
    return Memory()