import logging

from app.core.config import get_settings
from app.repositories.data_egine import SessionFactory

config = get_settings()
logger = logging.getLogger(__name__)



def get_session():
    with SessionFactory() as session:
        yield session