try:
    from groq import Groq
    GROQ_AVAILABLE = True
except ImportError:
    GROQ_AVAILABLE = False
    print("Warning: Groq library not installed. AI features will use fallback mode.")

from typing import List, Optional
from app.models.schemas import AISummaryRequest, AISummaryResponse
from app.config import settings


class AIService:
    def __init__(self):
        if GROQ_AVAILABLE and settings.groq_api_key:
            self.client = Groq(api_key=settings.groq_api_key)
        else:
            self.client = None
            if not GROQ_AVAILABLE:
                print("Groq not available - using fallback AI summaries")
    
    def summarize_news(self, articles: List[dict], symbol: str = "") -> AISummaryResponse:
        """Generate AI summary of news articles"""
        if not self.client:
            return self._fallback_summary(articles)
        
        # Prepare news text
        news_text = self._prepare_news_text(articles)
        
        # Create prompt
        prompt = f"""Analyze the following news articles about {symbol if symbol else 'the market'} and provide:
1. A concise summary in plain English (2-3 sentences)
2. Key points (3-5 bullet points)
3. Overall sentiment (bullish, bearish, or neutral)
4. Potential risks (if any)
5. Potential opportunities (if any)

News Articles:
{news_text}

Provide your response in JSON format with keys: summary, key_points, sentiment, risks, opportunities"""
        
        try:
            response = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "You are a financial analyst AI that explains market news in plain English for retail investors. Be concise, clear, and actionable."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                model="llama-3.3-70b-versatile",
                temperature=0.3,
                max_tokens=1000
            )
            
            # Parse response
            content = response.choices[0].message.content
            result = self._parse_ai_response(content)
            
            return AISummaryResponse(**result)
            
        except Exception as e:
            print(f"Error generating AI summary: {e}")
            return self._fallback_summary(articles)
    
    def analyze_text(self, text: str, context: Optional[str] = None) -> AISummaryResponse:
        """Analyze and summarize any text"""
        if not self.client:
            return AISummaryResponse(
                summary="AI service not configured",
                key_points=[],
                sentiment="neutral"
            )
        
        prompt = f"""Analyze the following text{' in the context of ' + context if context else ''}:

{text}

Provide:
1. A clear summary in plain English
2. Key takeaways (3-5 points)
3. Sentiment analysis
4. Any risks mentioned
5. Any opportunities mentioned

Response in JSON format."""
        
        try:
            response = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "You are a financial analyst AI. Explain complex financial information in simple terms."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                model="llama-3.3-70b-versatile",
                temperature=0.3,
                max_tokens=800
            )
            
            content = response.choices[0].message.content
            result = self._parse_ai_response(content)
            
            return AISummaryResponse(**result)
            
        except Exception as e:
            print(f"Error analyzing text: {e}")
            return AISummaryResponse(
                summary="Error analyzing text",
                key_points=[],
                sentiment="neutral"
            )
    
    def _prepare_news_text(self, articles: List[dict], max_articles: int = 10) -> str:
        """Prepare news articles text for AI"""
        text_parts = []
        
        for i, article in enumerate(articles[:max_articles], 1):
            title = article.get("title", "")
            description = article.get("description", "")
            text_parts.append(f"{i}. {title}")
            if description:
                text_parts.append(f"   {description}")
        
        return "\n".join(text_parts)
    
    def _parse_ai_response(self, content: str) -> dict:
        """Parse AI response to structured format"""
        import json
        import re
        
        # Try to extract JSON from response
        json_match = re.search(r'\{.*\}', content, re.DOTALL)
        if json_match:
            try:
                return json.loads(json_match.group())
            except:
                pass
        
        # Fallback parsing
        return {
            "summary": content[:500] if len(content) > 500 else content,
            "key_points": ["Analysis provided above"],
            "sentiment": "neutral",
            "risks": [],
            "opportunities": []
        }
    
    def _fallback_summary(self, articles: List[dict]) -> AISummaryResponse:
        """Fallback summary when AI is not available"""
        titles = [a.get("title", "") for a in articles[:5]]
        
        return AISummaryResponse(
            summary=f"Found {len(articles)} recent articles. Top stories include market updates and company news.",
            key_points=titles[:3],
            sentiment="neutral",
            risks=None,
            opportunities=None
        )
