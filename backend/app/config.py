from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=str(BASE_DIR / ".env"),
        extra="ignore"
    )

    app_name: str = "GTA Affordability"
    app_env: str = "development"
    debug: bool = False

    secret_key: str
    api_v1_prefix: str = "/api/v1"

    database_url: str
    database_pool_size: int = 10
    database_max_overflow: int = 20

    redis_url: str = "redis://localhost:6379/0"
    cache_ttl_seconds: int = 3600

    jwt_secret_key: str
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7

    walk_score_api_key: str = ""
    bank_of_canada_base_url: str = "https://www.bankofcanada.ca/valet"

    s3_endpoint_url: str = ""
    s3_access_key: str = ""
    s3_secret_key: str = ""
    s3_bucket_models: str = "ml-models"
    s3_bucket_data: str = "raw-data"

    celery_broker_url: str
    celery_result_backend: str

    sentry_dsn: str = ""

    @property
    def is_production(self) -> bool:
        return self.app_env == "production"


@lru_cache()
def get_settings() -> Settings:
    return Settings()