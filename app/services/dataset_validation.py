from io import BytesIO

import pandas as pd
from pandas import DataFrame

from app.core.config import get_settings
from app.core.exceptions import (
    EmptyDatasetError,
    UnparseableDatasetException,
)

settings = get_settings()


def parse_csv(file_bytes: bytes)-> DataFrame:
    try:
        df = pd.read_csv(BytesIO(file_bytes))
    except pd.errors.EmptyDataError as e:
        raise EmptyDatasetError("Dataset is empty") from e
    except pd.errors.ParserError as e:
        raise UnparseableDatasetException("File not supported") from e
    except UnicodeDecodeError as e:
        raise UnparseableDatasetException("File not supported") from e

    return df

