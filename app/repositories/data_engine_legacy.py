import hashlib
from uuid import NAMESPACE_URL, UUID, uuid5

from app.core.dataset import Dataset
from app.core.exceptions import (
    DatasetError,
    DatasetNotFoundError,
    DuplicateDatasetError,
)
from app.repositories.memory import Memory


# placeholder function for testing, will be replaced
async def save_dataset(dataset: Dataset, repo: Memory):
    try:
        await repo.save(dataset)
    except FileExistsError as ex:
        raise DatasetError from ex

async def get_dataset(dataset_id: UUID, repo: Memory) -> Dataset:
    return await repo.get(dataset_id)

async def list_all_datasets(repo:Memory) -> dict:
    return await repo.get_all()
    
def generate_content_hash(file_bytes: bytes) -> str:
    return hashlib.sha256(file_bytes).hexdigest()

def generate_dataset_id(filename:str, content_hash:str) -> UUID:
    return uuid5(NAMESPACE_URL, f"{filename}\x00{content_hash}")

async def delete_dataset_uuid(dataset_id: UUID, repo: Memory) -> None:
    await repo.delete(dataset_id)


async def ensure_not_duplicate(dataset_id: UUID, repo: Memory) -> None:
    if await repo.exists(dataset_id):
        raise DuplicateDatasetError

async def ensure_exists(dataset_id: UUID, repo: Memory) -> None:
    if not await repo.exists(dataset_id):
        raise DatasetNotFoundError
