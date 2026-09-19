from uuid import UUID

from app.core.dataset import Dataset
from app.core.exceptions import DatasetNotFoundError, DuplicateDatasetError
from app.repositories.datarepository import DatasetRepository
from app.services.dataset_ingestion import ingest_dataset


def create_dataset(file_bytes: bytes, name: str, repo: DatasetRepository) -> Dataset:

    dataset = ingest_dataset(file_bytes=file_bytes, dataset_name=name)
    if repo.dataset_exists(dataset_id=dataset.id):
        raise DuplicateDatasetError
    repo.create_dataset(dataset=dataset)
    return dataset


def update_dataset (dataset_id: UUID, file_bytes: bytes, name: str, repo: DatasetRepository) -> Dataset:

    dataset = ingest_dataset(file_bytes=file_bytes, dataset_name=name)
    if not repo.dataset_exists(dataset_id=dataset_id):
        raise DatasetNotFoundError
    repo.update_dataset(dataset=dataset, dataset_id=dataset_id)
    return dataset