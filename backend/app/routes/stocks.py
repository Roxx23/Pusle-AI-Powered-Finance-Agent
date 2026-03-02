from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.stock_service import StockService
from app.models.schemas import StockData, StockQuote

router = APIRouter(prefix="/stocks", tags=["stocks"])


@router.get("/{symbol}", response_model=StockData)
async def get_stock(symbol: str, db: Session = Depends(get_db)):
    """Get comprehensive stock data"""
    service = StockService(db)
    stock_data = service.get_stock_data(symbol.upper())
    
    if not stock_data:
        raise HTTPException(status_code=404, detail=f"Stock {symbol} not found")
    
    return stock_data


@router.get("/{symbol}/quote", response_model=StockQuote)
async def get_stock_quote(symbol: str, db: Session = Depends(get_db)):
    """Get real-time stock quote"""
    service = StockService(db)
    quote = service.get_stock_quote(symbol.upper())
    
    if not quote:
        raise HTTPException(status_code=404, detail=f"Quote for {symbol} not found")
    
    return quote
