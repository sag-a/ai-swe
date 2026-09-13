import pickle
from uuid import UUID

from app.core.dataset import Dataset, DatasetProfile
from app.core.exceptions import DatasetCorruptedError, DatasetNotFoundError
from app.repositories.db_models import DatasetModel


class DatasetRepository:
    """
    This will have the CRUD operations with the db
    read insert update exists delete etc
    """
    def __init__(self, session):
        self.session = session

    def _to_dataset_mapping(self, dataset: DatasetModel):
        try:
            loaded_dataframe = pickle.loads(dataset.df_bytes)
        except pickle.UnpicklingError as e:
            raise DatasetCorruptedError from e
        
        return Dataset(
            id=UUID(dataset.id),
            df=loaded_dataframe,
            profile=DatasetProfile.model_validate_json(dataset.profile_json),
            created_timestamp=dataset.created_timestamp,
            name=dataset.dataset_name,
            content_hash=dataset.content_hash
        )


    def get_dataset(self, dataset_id: UUID):
        res =  self.session.query(DatasetModel).filter_by(id=str(dataset_id)).first()
        if res:
            return self._to_dataset_mapping(res)
        else:
            raise DatasetNotFoundError

    def create_dataset(self, dataset: Dataset):
        ds_bytes = pickle.dumps(dataset.df)
        row = DatasetModel(
            id = str(dataset.id),
            df_bytes = ds_bytes,
            profile_json = dataset.profile.model_dump_json(),
            created_timestamp = dataset.created_timestamp,
            dataset_name = dataset.name,
            content_hash = dataset.content_hash
        )
        self.session.add(row)
        self.session.commit()

    def list_all_datasets(self):

        results = self.session.query(DatasetModel).all()
        datasets = []
        for result in results:
            datasets.append(self._to_dataset_mapping(result))
        return datasets    

    def dataset_exists(self, dataset_id: UUID):
        return self.session.query(DatasetModel.id).filter_by(id=str(dataset_id)).first() is not None
    def delete_dataset(self, dataset_id: UUID) -> None:
        row = self.session.query(DatasetModel).filter_by(id=str(dataset_id)).first()
        if row:
            self.session.delete(row)
            self.session.commit()
        else:
            raise DatasetNotFoundError

    def update_dataset(self, dataset: Dataset, dataset_id: UUID):
        row = self.session.query(DatasetModel).filter_by(id=str(dataset_id)).first()
        if row:
            self.session.delete(row)
            self.session.commit()
            self.create_dataset(dataset=dataset)
        else:
            raise DatasetNotFoundError
