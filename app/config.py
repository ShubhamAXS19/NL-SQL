from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    gemini_api_key: str
    redis_url: str = "redis://localhost:6379"
    logfire_token: str
    cache_mode: str = "none"       # none | exact | semantic
    similarity_threshold: float = 0.92
    cache_ttl: int = 3600

    class Config:
        env_file = ".env"

settings = Settings()