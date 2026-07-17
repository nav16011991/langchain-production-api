"""
Centralized configuration for the application.
Uses Pydantic's BaseSettings to read from environment variables and .env files.
"""

from dotenv import load_dotenv
from pydantic_settings import BaseSettings
from functools import lru_cache


load_dotenv()


class Settings(BaseSettings):
    # General settings
    APP_ENV: str = "development"
    APP_VERSION: str = "1.0.0"
    LOG_LEVEL: str = "INFO"
    RATE_LIMIT: str = "20/minute"
    CACHE_TTL_SECONDS: int = 300
    MAX_RETRIES: int = 3

    # API Keys
    MODEL_API_TOKEN: str
    LANGSMITH_API_KEY: str
    LANGSMITH_TRACING: bool = True
    LANGSMITH_PROJECT: str

    PRIMARY_MODEL: str = "meta-llama/Llama-3.3-70B-Instruct"
    FALLBACK_MODEL: str = "mistralai/Mistral-Small-3.1"

    model_config: dict = {
        "env_file": ".env",
        "extra": "ignore",  # Ignore unknown environment variables
    }

    @property
    def is_production(self) -> bool:
        return self.APP_ENV.lower() == "production"
    
@lru_cache()
def get_settings() -> Settings:
    """Get the application settings, cached for performance."""
    return Settings()
    
