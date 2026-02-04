from pydantic_settings import BaseSettings,SettingsConfigDict
from functools import lru_cache

class Settings(BaseSettings):
    app_name:str="AI API"
    app_version:str="1.0.0"
    app_description:str="API de inteligencia artifial"

    host:str="0.0.0.0"
    port:int=8000
    debug:bool=True

    max_upload_size:int=10 * 1024 * 1024
    allowed_extensions:list[str]=[".pdf"]

    log_level:str="INFO"

    # Configuración de IA (para futuro uso con LLMs reales)
    ai_model_name: str = "mock-legal-ai"
    ai_temperature: float = 0.7
    ai_max_tokens: int = 1000

    # API Keys (para futuro)
    openai_api_key: str | None = None

    model_config=SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )

@lru_cache
def get_settings()->Settings:

    return Settings()
