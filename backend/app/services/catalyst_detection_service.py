from sqlalchemy.orm import Session
from app.database import Catalyst
from app.services.news_service import NewsService
from app.models.schemas import CatalystCreate, CatalystResponse
from app.config import settings
from groq import Groq
from datetime import datetime
from typing import List, Optional
import json
import re


class CatalystDetectionService:
    def __init__(self, db: Session):
        self.db = db
        self.news_service = NewsService(db)
        
        # Initialize Groq client
        if settings.groq_api_key:
            self.groq_client = Groq(api_key=settings.groq_api_key)
        else:
            self.groq_client = None
            print("[CATALYST DETECTION] Warning: GROQ_API_KEY not set")
    
    def extract_catalysts(self, portfolio_id: int, symbol: str) -> List[CatalystResponse]:
        """
        Extract upcoming catalysts from recent news using AI
        """
        print(f"[CATALYST DETECTION] Extracting catalysts for {symbol}")
        
        # Get recent news
        news_response = self.news_service.get_news(symbol, limit=10)
        
        if not news_response.articles or len(news_response.articles) == 0:
            print(f"[CATALYST DETECTION] No news found for {symbol}")
            return []
        
        if not self.groq_client:
            print("[CATALYST DETECTION] Groq client not available")
            return []
        
        # Prepare news summary for AI
        news_text = "\n\n".join([
            f"- {article.title}\n  {article.description or ''}"
            for article in news_response.articles[:10]
        ])
        
        # Ask AI to extract catalysts
        prompt = f"""You are a financial analyst. Analyze the following news for {symbol} and identify upcoming catalysts that could impact the stock price.

RECENT NEWS (last 7 days):
{news_text}

Extract all identifiable catalysts (upcoming events that could move the stock). For each catalyst:
1. Type: Choose ONE from: earnings, product_launch, acquisition, regulatory_approval, partnership
2. Description: Brief, specific description (1-2 sentences)
3. Event date: If mentioned, provide date in ISO format (YYYY-MM-DD) or null

Return a JSON array with this structure:
[
  {{
    "type": "earnings|product_launch|acquisition|regulatory_approval|partnership",
    "description": "Specific catalyst description",
    "event_date": "2024-01-15" or null
  }}
]

Only include real, specific catalysts mentioned in the news. If no catalysts, return empty array []."""

        try:
            print(f"[CATALYST DETECTION] Calling Groq API...")
            response = self.groq_client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
                max_tokens=1500
            )
            
            raw_content = response.choices[0].message.content
            print(f"[CATALYST DETECTION] Raw response: {raw_content[:200]}...")
            
            # Extract JSON from markdown code blocks if present
            json_match = re.search(r'```(?:json)?\s*(\[.*?\])\s*```', raw_content, re.DOTALL)
            if json_match:
                json_str = json_match.group(1)
            else:
                json_str = raw_content
            
            catalysts_data = json.loads(json_str)
            
            if not isinstance(catalysts_data, list):
                print(f"[CATALYST DETECTION] Expected array, got: {type(catalysts_data)}")
                return []
            
            print(f"[CATALYST DETECTION] Found {len(catalysts_data)} catalysts")
            
            # Store catalysts in database with deduplication
            created_catalysts = []
            for catalyst_data in catalysts_data:
                # Parse event date if provided
                event_date = None
                if catalyst_data.get("event_date"):
                    try:
                        event_date = datetime.fromisoformat(catalyst_data["event_date"])
                    except:
                        pass
                
                # Check if similar catalyst already exists
                existing = self.db.query(Catalyst).filter(
                    Catalyst.portfolio_id == portfolio_id,
                    Catalyst.symbol == symbol,
                    Catalyst.type == catalyst_data["type"]
                ).first()
                
                if existing:
                    # Update existing catalyst
                    existing.description = catalyst_data["description"]
                    if event_date:
                        existing.event_date = event_date
                    existing.detected_at = datetime.utcnow()
                    self.db.commit()
                    self.db.refresh(existing)
                    created_catalysts.append(CatalystResponse.from_orm(existing))
                else:
                    # Create new catalyst
                    new_catalyst = Catalyst(
                        portfolio_id=portfolio_id,
                        symbol=symbol,
                        type=catalyst_data["type"],
                        description=catalyst_data["description"],
                        event_date=event_date,
                        detected_at=datetime.utcnow()
                    )
                    self.db.add(new_catalyst)
                    self.db.commit()
                    self.db.refresh(new_catalyst)
                    created_catalysts.append(CatalystResponse.from_orm(new_catalyst))
            
            return created_catalysts
        
        except Exception as e:
            print(f"[CATALYST DETECTION ERROR] {type(e).__name__}: {e}")
            import traceback
            traceback.print_exc()
            return []
    
    def get_catalysts(self, portfolio_id: int, symbol: str = None) -> List[CatalystResponse]:
        """Get catalysts for portfolio or specific symbol"""
        query = self.db.query(Catalyst).filter(Catalyst.portfolio_id == portfolio_id)
        
        if symbol:
            query = query.filter(Catalyst.symbol == symbol)
        
        query = query.order_by(Catalyst.event_date.asc().nulls_last(), Catalyst.detected_at.desc())
        
        catalysts = query.all()
        return [CatalystResponse.from_orm(catalyst) for catalyst in catalysts]
    
    def delete_catalyst(self, catalyst_id: int) -> bool:
        """Delete a catalyst"""
        catalyst = self.db.query(Catalyst).filter(Catalyst.id == catalyst_id).first()
        if not catalyst:
            return False
        
        self.db.delete(catalyst)
        self.db.commit()
        return True
