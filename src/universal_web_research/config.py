from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "development"
    log_level: str = "INFO"
    user_agent: str = (
        "UniversalWebResearch/0.2 "
        "(+https://github.com/vladimiracunadev-create/universal-web-research)"
    )
    request_timeout_seconds: float = 12.0
    max_document_bytes: int = 5_000_000
    respect_robots: bool = True
    cache_path: Path = Path.home() / ".cache" / "universal-web-research" / "cache.sqlite3"

    cache_ttl_seconds: int = 3600

    search_providers: str = "auto"
    mwmbl_url: str = "https://mwmbl.org"
    marginalia_url: str = "https://api2.marginalia-search.com"
    marginalia_api_key: str = "public"
    searxng_url: str | None = None

    brave_api_key: str | None = None
    tavily_api_key: str | None = None
    serper_api_key: str | None = None

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
