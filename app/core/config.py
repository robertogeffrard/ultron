from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Global application configuration.

    Values are automatically loaded from a .env file.
    """

    APP_NAME: str = "Ultron"
    VERSION: str = "0.1.0"

    DEBUG: bool = True

    HOME_ASSISTANT_URL: str = "http://homeassistant.local:8123"
    HOME_ASSISTANT_TOKEN: str = ""

    OLLAMA_URL: str = "http://localhost:11434"

    LOG_LEVEL: str = "INFO"

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=False,
    )


settings = Settings()