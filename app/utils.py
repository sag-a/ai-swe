from pathlib import Path

from app.core.config import get_settings
from app.core.exceptions import (
    EmptyDatasetError,
    FileTooLargeError,
    UnparseableDatasetException,
)

settings = get_settings()

def validate_file(file_name:str, file_size:int):
    file_type_suffix = Path(file_name).suffix
    if file_type_suffix.lower() not in settings.allowed_file_types:
        raise UnparseableDatasetException
    if file_size > settings.max_allowed_file_size_bytes:
        raise FileTooLargeError 
    if file_size < 1:
        raise EmptyDatasetError
