from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.repositories.datarepository import DatasetRepository
from app.repositories.session import get_session


def get_repo(session: Annotated[Session, Depends(get_session)]) -> DatasetRepository:
    return DatasetRepository(session)
