from functools import lru_cache

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import get_settings

config = get_settings()

def create_url(
        user:str,
        password:str,
        host:str,
        port:str|int,
        database: str,
        timeout:int = 50_000
) -> str:
    return(
        f"postgresql://{user}:{password}"
        f"@{host}:{port}/{database}"
        f"?options=-c%20statement_timeout={timeout}"
    )

@lru_cache
def get_engine():
    url = create_url(user=config.db_username, password=config.db_password, host=config.db_host, port=config.db_port, database=config.db_name) 
    return create_engine(url, pool_size=10, pool_timeout=3600)

SessionFactory = sessionmaker(bind=get_engine())