from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    debug: bool = False
    app_name: str = "WinDoor AI"
    groq_api_key: str = ""
    database_url: str = ""
    model_config = SettingsConfigDict(
        env_file = ".env",
        env_file_encoding="utf-8"
    )
    settings = Settings()

