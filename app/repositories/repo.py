from app.repositories.session import get_session
from sqlalchemy.orm import Session
from fastapi import Depends
from app.repositories.datarepository import DatasetRepository

from typing import Annotated


def get_repo(session: Annotated[Session, Depends(get_session)]) -> DatasetRepository:
    return DatasetRepository(session)
