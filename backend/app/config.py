from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    groq_api_key: str = ""
    news_api_key: str = ""
    finnhub_api_key: str = ""
    database_url: str = "sqlite:///./database/pulse.db"
    cors_origins: str = "http://localhost:3000,http://localhost:5173"
    host: str = "0.0.0.0"
    port: int = 8000
    stock_cache_ttl: int = 60
    news_cache_ttl: int = 1800
    
    class Config:
        env_file = ".env"
        case_sensitive = False
    
    @property
    def cors_origins_list(self) -> List[str]:
        return [origin.strip() for origin in self.cors_origins.split(",")]


settings = Settings()
