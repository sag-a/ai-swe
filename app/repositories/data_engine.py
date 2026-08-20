import hashlib
from uuid import NAMESPACE_URL, UUID, uuid5

from app.core.dataset import Dataset
from app.core.exceptions import (
    DatasetError,
    DuplicateDatasetError,
)
from app.repositories.memory import Memory


# placeholder function for testing, will be replaced
async def save_dataset(dataset: Dataset, repo: Memory):
    try:
        repo.save(dataset)
    except FileExistsError as ex:
        raise DatasetError from ex

async def get_dataset(dataset_id: UUID, repo: Memory) -> Dataset:
    return repo.get(dataset_id)
    
def generate_content_hash(file_bytes: bytes) -> str:
    return hashlib.sha256(file_bytes).hexdigest()

def generate_dataset_id(filename:str, content_hash:str) -> UUID:
    return uuid5(NAMESPACE_URL, f"{filename}\x00{content_hash}")

async def ensure_not_duplicate(dataset_id: UUID, repo: Memory):
    if repo.exists(dataset_id):
        raise DuplicateDatasetError
