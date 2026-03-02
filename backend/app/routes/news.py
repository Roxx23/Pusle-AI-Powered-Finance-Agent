from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.news_service import NewsService
from app.models.schemas import NewsResponse

router = APIRouter(prefix="/news", tags=["news"])


@router.get("", response_model=NewsResponse)
async def get_news(
    query: str = Query(..., description="Search query or stock symbol"),
    limit: int = Query(20, ge=1, le=100, description="Number of articles to return"),
    db: Session = Depends(get_db)
):
    """Get news articles for a query or symbol"""
    service = NewsService(db)
    news = service.get_news(query, limit)
    
    return news
