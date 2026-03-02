from sqlalchemy.orm import Session
from app.database import Risk
from app.services.news_service import NewsService
from app.models.schemas import RiskCreate, RiskResponse
from app.config import settings
from groq import Groq
from datetime import datetime
from typing import List
import json
import re


class RiskDetectionService:
    def __init__(self, db: Session):
        self.db = db
        self.news_service = NewsService(db)
        
        # Initialize Groq client
        if settings.groq_api_key:
            self.groq_client = Groq(api_key=settings.groq_api_key)
        else:
            self.groq_client = None
            print("[RISK DETECTION] Warning: GROQ_API_KEY not set")
    
    def analyze_risks(self, portfolio_id: int, symbol: str) -> List[RiskResponse]:
        """
        Analyze recent news for a symbol and extract risks using AI
        """
        print(f"[RISK DETECTION] Analyzing risks for {symbol}")
        
        # Get recent news
        news_response = self.news_service.get_news(symbol, limit=10)
        
        if not news_response.articles or len(news_response.articles) == 0:
            print(f"[RISK DETECTION] No news found for {symbol}")
            return []
        
        if not self.groq_client:
            print("[RISK DETECTION] Groq client not available")
            return []
        
        # Prepare news summary for AI
        news_text = "\n\n".join([
            f"- {article.title}\n  {article.description or ''}"
            for article in news_response.articles[:10]
        ])
        
        # Ask AI to extract risks
        prompt = f"""You are a financial risk analyst. Analyze the following news for {symbol} and identify specific risks to investors.

RECENT NEWS (last 7 days):
{news_text}

Extract all identifiable risks. For each risk:
1. Category: Choose ONE from: regulatory, competitive, macro, operational, financial
2. Severity: Choose ONE from: low, medium, high, critical
3. Description: Brief, specific description (1-2 sentences)

Return a JSON array with this structure:
[
  {{
    "category": "regulatory|competitive|macro|operational|financial",
    "severity": "low|medium|high|critical",
    "description": "Specific risk description"
  }}
]

Only include real, specific risks mentioned in the news. If no significant risks, return empty array []."""

        try:
            print(f"[RISK DETECTION] Calling Groq API...")
            response = self.groq_client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
                max_tokens=1500
            )
            
            raw_content = response.choices[0].message.content
            print(f"[RISK DETECTION] Raw response: {raw_content[:200]}...")
            
            # Extract JSON from markdown code blocks if present
            json_match = re.search(r'```(?:json)?\s*(\[.*?\])\s*```', raw_content, re.DOTALL)
            if json_match:
                json_str = json_match.group(1)
            else:
                json_str = raw_content
            
            risks_data = json.loads(json_str)
            
            if not isinstance(risks_data, list):
                print(f"[RISK DETECTION] Expected array, got: {type(risks_data)}")
                return []
            
            print(f"[RISK DETECTION] Found {len(risks_data)} risks")
            
            # Store risks in database with deduplication
            created_risks = []
            for risk_data in risks_data:
                # Check if similar risk already exists (same symbol, category, similar description)
                existing = self.db.query(Risk).filter(
                    Risk.portfolio_id == portfolio_id,
                    Risk.symbol == symbol,
                    Risk.category == risk_data["category"],
                    Risk.resolved == False
                ).first()
                
                if existing:
                    # Update existing risk if description changed
                    if existing.description != risk_data["description"]:
                        existing.description = risk_data["description"]
                        existing.severity = risk_data["severity"]
                        existing.detected_at = datetime.utcnow()
                        self.db.commit()
                        self.db.refresh(existing)
                        created_risks.append(RiskResponse.from_orm(existing))
                else:
                    # Create new risk
                    new_risk = Risk(
                        portfolio_id=portfolio_id,
                        symbol=symbol,
                        category=risk_data["category"],
                        severity=risk_data["severity"],
                        description=risk_data["description"],
                        detected_at=datetime.utcnow()
                    )
                    self.db.add(new_risk)
                    self.db.commit()
                    self.db.refresh(new_risk)
                    created_risks.append(RiskResponse.from_orm(new_risk))
            
            return created_risks
        
        except Exception as e:
            print(f"[RISK DETECTION ERROR] {type(e).__name__}: {e}")
            import traceback
            traceback.print_exc()
            return []
    
    def get_risks(self, portfolio_id: int, symbol: str = None, include_resolved: bool = False) -> List[RiskResponse]:
        """Get risks for portfolio or specific symbol"""
        query = self.db.query(Risk).filter(Risk.portfolio_id == portfolio_id)
        
        if symbol:
            query = query.filter(Risk.symbol == symbol)
        
        if not include_resolved:
            query = query.filter(Risk.resolved == False)
        
        query = query.order_by(Risk.detected_at.desc())
        
        risks = query.all()
        return [RiskResponse.from_orm(risk) for risk in risks]
    
    def resolve_risk(self, risk_id: int) -> RiskResponse:
        """Mark a risk as resolved"""
        risk = self.db.query(Risk).filter(Risk.id == risk_id).first()
        if not risk:
            raise ValueError("Risk not found")
        
        risk.resolved = True
        risk.resolved_at = datetime.utcnow()
        self.db.commit()
        self.db.refresh(risk)
        
        return RiskResponse.from_orm(risk)
