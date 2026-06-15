from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file="../.env", env_file_encoding="utf-8", extra="ignore")

    dalet_graphql_endpoint: str = Field(alias="DALET_GRAPHQL_ENDPOINT")
    dalet_api_key: str = Field(alias="DALET_API_KEY")
    app_secret_key: str = Field(alias="APP_SECRET_KEY", min_length=24)
    database_url: str = Field(default="sqlite:///./data/app.db", alias="DATABASE_URL")
    app_user_email: str = Field(default="admin@example.com", alias="APP_USER_EMAIL")
    app_user_password: str = Field(alias="APP_USER_PASSWORD", min_length=8)
    dalet_api_key_header: str = Field(default="Authorization", alias="DALET_API_KEY_HEADER")
    dalet_api_key_prefix: str = Field(default="Pyramid", alias="DALET_API_KEY_PREFIX")


@lru_cache
def get_settings() -> Settings:
    return Settings()
