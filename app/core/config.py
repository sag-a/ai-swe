from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")
    max_allowed_file_size_bytes: int = 100
    allowed_file_types: set[str] = {".csv"}
    db_username: str
    db_password: str
    db_host: str = "localhost"
    db_port: int = 5432
    db_name: str = "ai_swe_db"



# this caches the settings so it only builds them once;
# after that it returns the cached stuff.
@lru_cache
def get_settings() -> Settings:
    return Settings()
