from uuid import UUID, uuid4

from pandas import DataFrame

from app.core.config import get_settings
from app.core.exceptions import DatasetError

get_settings()

# placeholder function for testing, will be replaced
async def save_dataset(df: DataFrame) -> UUID:
    try:
        dataset_id = uuid4()
        df.to_csv(str(dataset_id), encoding='utf-8-sig', sep=",")
    except FileExistsError as ex:
        raise DatasetError from ex
    return dataset_id