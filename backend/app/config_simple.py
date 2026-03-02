import os
from typing import List
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Settings:
    def __init__(self):
        # API Keys
        self.groq_api_key = os.getenv("GROQ_API_KEY", "")
        self.news_api_key = os.getenv("NEWS_API_KEY", "")
        self.finnhub_api_key = os.getenv("FINNHUB_API_KEY", "")
        
        # Database
        self.database_url = os.getenv("DATABASE_URL", "sqlite:///./database/pulse.db")
        
        # CORS
        self.cors_origins = os.getenv("CORS_ORIGINS", "http://localhost:3000,http://localhost:5173")
        
        # Server
        self.host = os.getenv("HOST", "0.0.0.0")
        self.port = int(os.getenv("PORT", "8000"))
        
        # Cache settings (in seconds)
        self.stock_cache_ttl = int(os.getenv("STOCK_CACHE_TTL", "60"))
        self.news_cache_ttl = int(os.getenv("NEWS_CACHE_TTL", "1800"))
    
    @property
    def cors_origins_list(self) -> List[str]:
        return [origin.strip() for origin in self.cors_origins.split(",")]


settings = Settings()
