from datetime import UTC, datetime

from app. services.profiling_service import profiling_service

from app.core.dataset import Dataset
from app.repositories.data_engine_legacy import (
    generate_content_hash,
    generate_dataset_id,
)
from app.services.dataset_validation import parse_csv


def ingest_dataset(file_bytes:bytes , dataset_name: str):
    content_hash = generate_content_hash(file_bytes=file_bytes)
    dataset_id = generate_dataset_id(filename=dataset_name, content_hash=content_hash)
    df = parse_csv(file_bytes=file_bytes)
    dataset_profile = profiling_service(df=df)

    return Dataset(
        id=dataset_id,
        name=dataset_name,
        df=df,
        profile=dataset_profile,
        created_timestamp=datetime.now(UTC),
        content_hash=content_hash
)