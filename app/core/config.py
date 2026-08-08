from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")
    maximum_allowed_size_mb: int = 100
    allowed_file_types: set[str] = {".csv"}


@lru_cache
# this caches the settings so it only builds them once;
# after that it returns the cached stuff.
def get_settings() -> Settings:
    return Settings()
