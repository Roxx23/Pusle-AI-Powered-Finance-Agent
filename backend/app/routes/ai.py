from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.ai_service import AIService
from app.services.news_service import NewsService
from app.models.schemas import AISummaryRequest, AISummaryResponse
from typing import Optional

router = APIRouter(prefix="/ai", tags=["ai"])


@router.post("/summarize", response_model=AISummaryResponse)
async def summarize_text(request: AISummaryRequest):
    """Generate AI summary of text"""
    service = AIService()
    summary = service.analyze_text(request.text, request.context)
    
    return summary


@router.get("/summarize-news", response_model=AISummaryResponse)
async def summarize_news(
    symbol: str,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """Get AI summary of latest news for a symbol"""
    # Fetch news
    news_service = NewsService(db)
    news_response = news_service.get_news(symbol, limit)
    
    if not news_response.articles:
        raise HTTPException(status_code=404, detail=f"No news found for {symbol}")
    
    # Generate AI summary
    ai_service = AIService()
    articles_dict = [article.model_dump() for article in news_response.articles]
    summary = ai_service.summarize_news(articles_dict, symbol)
    
    return summary
