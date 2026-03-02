import requests
from typing import List, Optional
from app.models.schemas import NewsArticle, NewsResponse
from app.config import settings
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.database import CachedNews
import json


class NewsService:
    def __init__(self, db: Session):
        self.db = db
        self.newsapi_key = settings.news_api_key
        self.finnhub_key = settings.finnhub_api_key
    
    def get_news(self, query: str, limit: int = 20) -> NewsResponse:
        """Get news articles for a query/symbol"""
        cached = self._get_cached_news(query)
        if cached:
            return NewsResponse(**json.loads(cached.data))
        
        articles = []
        
        # Try NewsAPI first
        if self.newsapi_key:
            articles.extend(self._fetch_from_newsapi(query, limit))
        
        # Try Finnhub if we need more articles
        if len(articles) < limit and self.finnhub_key:
            articles.extend(self._fetch_from_finnhub(query, limit - len(articles)))
        
        response = NewsResponse(
            articles=articles[:limit],
            total=len(articles)
        )
        
        self._cache_news(query, response)
        return response
    
    def _fetch_from_newsapi(self, query: str, limit: int) -> List[NewsArticle]:
        """Fetch news from NewsAPI"""
        try:
            url = "https://newsapi.org/v2/everything"
            params = {
                "q": query,
                "apiKey": self.newsapi_key,
                "language": "en",
                "sortBy": "publishedAt",
                "pageSize": limit
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            articles = []
            for article in data.get("articles", []):
                articles.append(NewsArticle(
                    title=article.get("title", ""),
                    source=article.get("source", {}).get("name", "Unknown"),
                    url=article.get("url", ""),
                    published_at=article.get("publishedAt", ""),
                    description=article.get("description"),
                    image_url=article.get("urlToImage")
                ))
            
            return articles
        except Exception as e:
            print(f"Error fetching from NewsAPI: {e}")
            return []
    
    def _fetch_from_finnhub(self, symbol: str, limit: int) -> List[NewsArticle]:
        """Fetch news from Finnhub"""
        try:
            url = "https://finnhub.io/api/v1/company-news"
            today = datetime.now().strftime("%Y-%m-%d")
            week_ago = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
            
            params = {
                "symbol": symbol,
                "from": week_ago,
                "to": today,
                "token": self.finnhub_key
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            articles = []
            for article in data[:limit]:
                articles.append(NewsArticle(
                    title=article.get("headline", ""),
                    source=article.get("source", "Finnhub"),
                    url=article.get("url", ""),
                    published_at=datetime.fromtimestamp(article.get("datetime", 0)).isoformat(),
                    description=article.get("summary"),
                    image_url=article.get("image")
                ))
            
            return articles
        except Exception as e:
            print(f"Error fetching from Finnhub: {e}")
            return []
    
    def _get_cached_news(self, query: str) -> Optional[CachedNews]:
        """Get cached news if fresh"""
        cached = self.db.query(CachedNews).filter(
            CachedNews.query == query.lower()
        ).first()
        
        if cached:
            age = (datetime.utcnow() - cached.cached_at).total_seconds()
            if age < settings.news_cache_ttl:
                return cached
        
        return None
    
    def _cache_news(self, query: str, response: NewsResponse):
        """Cache news data"""
        cached = self.db.query(CachedNews).filter(
            CachedNews.query == query.lower()
        ).first()
        
        data_json = response.model_dump_json()
        
        if cached:
            cached.data = data_json
            cached.cached_at = datetime.utcnow()
        else:
            cached = CachedNews(
                query=query.lower(),
                data=data_json,
                cached_at=datetime.utcnow()
            )
            self.db.add(cached)
        
        self.db.commit()
