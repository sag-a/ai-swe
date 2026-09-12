from app.repositories.data_egine import SessionFactory
import logging
from app.core.config import get_settings

config = get_settings()
logger = logging.getLogger(__name__)



def get_session():
    with SessionFactory() as session:
        yield session