from uuid import UUID

from pandas import DataFrame

from app.core.exceptions import DatasetError, DatasetNotFoundError
from app.repositories.memory import get_memory

memory_dict = get_memory()
# placeholder function for testing, will be replaced
async def save_dataset(df: DataFrame, content_hash: str) -> UUID:
    try:
        dataset_id = memory_dict.save(df, content_hash)
    except FileExistsError as ex:
        raise DatasetError from ex
    return dataset_id

async def get_dataset(dataset_id: UUID) -> DataFrame:
    try:
        df = memory_dict.get(dataset_id) 
        if df is not None:
            return df
        else:
            raise DatasetNotFoundError
    except TypeError as ex:
        raise DatasetError from ex
    except AttributeError:
        raise DatasetError
    
    