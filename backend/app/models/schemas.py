from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class StockQuote(BaseModel):
    symbol: str
    name: str
    price: float
    change: float
    change_percent: float
    volume: Optional[int] = None
    market_cap: Optional[float] = None
    pe_ratio: Optional[float] = None
    dividend_yield: Optional[float] = None
    fifty_two_week_high: Optional[float] = None
    fifty_two_week_low: Optional[float] = None


class StockData(BaseModel):
    symbol: str
    name: str
    quote: StockQuote
    about: Optional[str] = None
    sector: Optional[str] = None
    industry: Optional[str] = None


class NewsArticle(BaseModel):
    title: str
    source: str
    url: str
    published_at: str
    description: Optional[str] = None
    image_url: Optional[str] = None
    sentiment: Optional[str] = None


class NewsResponse(BaseModel):
    articles: List[NewsArticle]
    total: int


class AISummaryRequest(BaseModel):
    text: str
    context: Optional[str] = None


class AISummary(BaseModel):
    summary: str
    key_points: List[str]
    sentiment: str
    risks: Optional[List[str]] = None
    opportunities: Optional[List[str]] = None


AISummaryResponse = AISummary  # Alias for backward compatibility


# Phase 2: Portfolio Schemas
class TransactionCreate(BaseModel):
    symbol: str
    transaction_type: str  # "buy" or "sell"
    shares: float
    price: float
    date: Optional[datetime] = None
    notes: Optional[str] = None


class TransactionResponse(BaseModel):
    id: int
    portfolio_id: int
    symbol: str
    transaction_type: str
    shares: float
    price: float
    total: float
    date: datetime
    notes: Optional[str] = None
    
    class Config:
        from_attributes = True


class HoldingResponse(BaseModel):
    id: int
    symbol: str
    shares: float
    average_cost: float
    current_price: Optional[float] = None
    market_value: Optional[float] = None
    total_cost: Optional[float] = None
    gain_loss: Optional[float] = None
    gain_loss_percent: Optional[float] = None
    
    class Config:
        from_attributes = True


class PortfolioCreate(BaseModel):
    name: str = "My Portfolio"


class PortfolioResponse(BaseModel):
    id: int
    name: str
    total_value: Optional[float] = None
    total_cost: Optional[float] = None
    total_gain_loss: Optional[float] = None
    total_gain_loss_percent: Optional[float] = None
    holdings_count: int = 0
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class PortfolioDetail(BaseModel):
    id: int
    name: str
    holdings: List[HoldingResponse]
    recent_transactions: List[TransactionResponse]
    total_value: Optional[float] = None
    total_cost: Optional[float] = None
    total_gain_loss: Optional[float] = None
    total_gain_loss_percent: Optional[float] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# Phase 3: Thesis Schemas
class ThesisCreate(BaseModel):
    symbol: str
    content: str


class ThesisUpdate(BaseModel):
    content: str


class ThesisResponse(BaseModel):
    id: int
    portfolio_id: int
    symbol: str
    content: str
    created_at: datetime
    updated_at: datetime
    last_checked_at: Optional[datetime] = None
    health_status: str
    health_notes: Optional[str] = None
    
    class Config:
        from_attributes = True


class ThesisHealthCheck(BaseModel):
    symbol: str
    health_status: str  # "valid", "watch", "challenged"
    health_score: float  # 0-100
    summary: str
    concerns: List[str]
    supporting_evidence: List[str]


# Risk schemas
class RiskCreate(BaseModel):
    symbol: str
    category: str  # "regulatory", "competitive", "macro", "operational", "financial"
    severity: str  # "low", "medium", "high", "critical"
    description: str


class RiskResponse(BaseModel):
    id: int
    portfolio_id: int
    symbol: str
    category: str
    severity: str
    description: str
    detected_at: datetime
    resolved: bool
    resolved_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


# Catalyst schemas
class CatalystCreate(BaseModel):
    symbol: str
    type: str  # "earnings", "product_launch", "acquisition", "regulatory_approval", "partnership"
    description: str
    event_date: Optional[datetime] = None


class CatalystResponse(BaseModel):
    id: int
    portfolio_id: int
    symbol: str
    type: str
    description: str
    event_date: Optional[datetime] = None
    detected_at: datetime
    
    class Config:
        from_attributes = True


# Scan result schema
class ScanResult(BaseModel):
    portfolio_id: int
    risks_detected: int
    catalysts_detected: int
    symbols_scanned: List[str]
    scanned_at: datetime
