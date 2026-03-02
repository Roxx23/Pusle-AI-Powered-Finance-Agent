from sqlalchemy.orm import Session
from app.database import Thesis
from app.models.schemas import ThesisCreate, ThesisUpdate, ThesisResponse, ThesisHealthCheck
from app.services.news_service import NewsService
from app.config import settings
from typing import List, Optional
from datetime import datetime
from groq import Groq

class ThesisService:
    def __init__(self, db: Session):
        self.db = db
        self.news_service = NewsService(db)  # Pass db to NewsService
        self.groq_client = None
        if settings.groq_api_key:
            self.groq_client = Groq(api_key=settings.groq_api_key)
    
    def create_or_update_thesis(self, portfolio_id: int, thesis: ThesisCreate) -> Thesis:
        """Create a new thesis or update existing one"""
        existing = self.db.query(Thesis).filter(
            Thesis.portfolio_id == portfolio_id,
            Thesis.symbol == thesis.symbol.upper()
        ).first()
        
        if existing:
            existing.content = thesis.content
            existing.updated_at = datetime.utcnow()
            existing.health_status = "unknown"  # Reset health status on update
            self.db.commit()
            self.db.refresh(existing)
            return existing
        else:
            db_thesis = Thesis(
                portfolio_id=portfolio_id,
                symbol=thesis.symbol.upper(),
                content=thesis.content
            )
            self.db.add(db_thesis)
            self.db.commit()
            self.db.refresh(db_thesis)
            return db_thesis
    
    def get_thesis(self, portfolio_id: int, symbol: str) -> Optional[Thesis]:
        """Get thesis for a specific symbol"""
        return self.db.query(Thesis).filter(
            Thesis.portfolio_id == portfolio_id,
            Thesis.symbol == symbol.upper()
        ).first()
    
    def list_theses(self, portfolio_id: int) -> List[Thesis]:
        """List all theses in a portfolio"""
        return self.db.query(Thesis).filter(
            Thesis.portfolio_id == portfolio_id
        ).all()
    
    def delete_thesis(self, portfolio_id: int, symbol: str) -> bool:
        """Delete a thesis"""
        thesis = self.get_thesis(portfolio_id, symbol)
        if thesis:
            self.db.delete(thesis)
            self.db.commit()
            return True
        return False
    
    def check_thesis_health(self, portfolio_id: int, symbol: str) -> ThesisHealthCheck:
        """Check if thesis is still valid against recent news"""
        thesis = self.get_thesis(portfolio_id, symbol)
        
        if not thesis:
            return ThesisHealthCheck(
                symbol=symbol,
                health_status="unknown",
                health_score=0,
                summary="No thesis found for this symbol",
                concerns=[],
                supporting_evidence=[]
            )
        
        # Get recent news
        news_response = self.news_service.get_news(query=symbol, limit=10)
        
        # Debug logging
        print(f"[THESIS HEALTH] Checking {symbol}")
        print(f"[THESIS HEALTH] News articles found: {len(news_response.articles) if news_response.articles else 0}")
        print(f"[THESIS HEALTH] Groq client available: {self.groq_client is not None}")
        
        if not news_response.articles or not self.groq_client:
            # No news or AI unavailable - can't check
            reason = "no news" if not news_response.articles else "AI unavailable"
            print(f"[THESIS HEALTH] Returning unknown status - reason: {reason}")
            return ThesisHealthCheck(
                symbol=symbol,
                health_status="unknown",
                health_score=50,
                summary=f"Unable to check thesis health ({reason})",
                concerns=[],
                supporting_evidence=[]
            )
        
        # Prepare news summary for AI
        news_text = "\n\n".join([
            f"- {article.title}\n  {article.description or ''}"
            for article in news_response.articles[:5]
        ])
        
        # Ask AI to compare thesis with news
        prompt = f"""You are analyzing an investment thesis against recent news.

INVESTMENT THESIS:
{thesis.content}

RECENT NEWS (last 5 articles):
{news_text}

Analyze if the investment thesis is still valid based on the recent news. Provide:
1. Health status: "valid", "watch", or "challenged"
2. Health score: 0-100 (100 = fully supported, 0 = completely contradicted)
3. Brief summary (2-3 sentences)
4. List of concerns (things that challenge the thesis)
5. List of supporting evidence (things that support the thesis)

Return a JSON object with this structure:
{{
  "health_status": "valid|watch|challenged",
  "health_score": 0-100,
  "summary": "Brief analysis",
  "concerns": ["concern1", "concern2"],
  "supporting_evidence": ["evidence1", "evidence2"]
}}"""

        try:
            print(f"[THESIS HEALTH] Calling Groq API...")
            response = self.groq_client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
                max_tokens=1000
            )
            
            print(f"[THESIS HEALTH] Groq response received")
            raw_content = response.choices[0].message.content
            print(f"[THESIS HEALTH] Raw response: {raw_content}")
            
            import json
            import re
            
            # Extract JSON from markdown code blocks if present
            json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', raw_content, re.DOTALL)
            if json_match:
                json_str = json_match.group(1)
            else:
                json_str = raw_content
            
            print(f"[THESIS HEALTH] Parsing JSON: {json_str[:200]}...")
            result = json.loads(json_str)
            
            print(f"[THESIS HEALTH] Parsed result: status={result['health_status']}, score={result['health_score']}")
            
            # Update thesis in database
            thesis.last_checked_at = datetime.utcnow()
            thesis.health_status = result["health_status"]
            thesis.health_notes = result["summary"]
            self.db.commit()
            
            return ThesisHealthCheck(
                symbol=symbol,
                health_status=result["health_status"],
                health_score=result["health_score"],
                summary=result["summary"],
                concerns=result.get("concerns", []),
                supporting_evidence=result.get("supporting_evidence", [])
            )
        
        except Exception as e:
            print(f"[THESIS HEALTH ERROR] {type(e).__name__}: {e}")
            import traceback
            traceback.print_exc()
            return ThesisHealthCheck(
                symbol=symbol,
                health_status="unknown",
                health_score=50,
                summary=f"Error analyzing thesis: {str(e)}",
                concerns=[],
                supporting_evidence=[]
            )
