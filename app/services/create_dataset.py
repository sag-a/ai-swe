from uuid import UUID

from app.core.dataset import Dataset
from app.repositories.data_engine_legacy import (
    delete_dataset_uuid,
    ensure_exists,
    ensure_not_duplicate,
    save_dataset,
)
from app.repositories.datarepository import DatasetRepository
from app.services.dataset_ingestion import ingest_dataset


async def create_dataset(file_bytes: bytes, name: str, repo: DatasetRepository) -> Dataset:

    dataset = ingest_dataset(file_bytes=file_bytes, dataset_name=name)
    await ensure_not_duplicate(dataset_id=dataset.id, repo=repo)
    await save_dataset(dataset=dataset, repo=repo)
    return dataset


async def update_dataset (dataset_id: UUID, file_bytes: bytes, name: str, repo: DatasetRepository) -> Dataset:

    dataset = ingest_dataset(file_bytes=file_bytes, dataset_name=name)
    await ensure_exists(dataset_id=dataset_id, repo=repo)
    await save_dataset(dataset=dataset, repo=repo)
    # if dataset #2 is the exact same then the dataset id will be the same as 
    # the first and so this will upload it and then delete it -> 404
    # so we check the edge case
    if dataset.id != dataset_id:
        await delete_dataset_uuid(dataset_id=dataset_id, repo=repo)
    return dataset