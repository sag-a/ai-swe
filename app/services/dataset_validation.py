from io import BytesIO
from pathlib import Path

from pandas import DataFrame
import pandas as pd

from app.core.config import get_settings
from app.core.exceptions import (
    EmptyDatasetError,
    FileTooLargeError,
    UnparseableDatasetException,
)

settings = get_settings()

async def validate_file(file_name:str, file_size:int):
    file_type_suffix = Path(file_name).suffix
    if file_type_suffix.lower() not in settings.allowed_file_types:
        raise UnparseableDatasetException
    if file_size > settings.max_allowed_file_size_bytes:
        raise FileTooLargeError 
    if file_size < 1:
        raise EmptyDatasetError


async def parse_csv(file: bytes)-> DataFrame:
    try:
        df = pd.read_csv(BytesIO(file))
    except pd.errors.EmptyDataError as e:
        raise EmptyDatasetError("Dataset is empty") from e
    except pd.errors.ParserError as e:
        raise UnparseableDatasetException("File not supported") from e
    except UnicodeDecodeError as e:
        raise UnparseableDatasetException("File not supported") from e

    return df
