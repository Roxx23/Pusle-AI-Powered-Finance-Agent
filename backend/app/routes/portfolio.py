from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.portfolio_service import PortfolioService
from app.models.schemas import (
    PortfolioCreate, PortfolioResponse, PortfolioDetail,
    TransactionCreate, TransactionResponse, HoldingResponse
)
from typing import List

router = APIRouter(prefix="/portfolio", tags=["portfolio"])


@router.post("", response_model=PortfolioResponse)
async def create_portfolio(portfolio: PortfolioCreate, db: Session = Depends(get_db)):
    """Create a new portfolio"""
    service = PortfolioService(db)
    db_portfolio = service.create_portfolio(portfolio)
    return service.get_portfolio_summary(db_portfolio.id)


@router.get("", response_model=List[PortfolioResponse])
async def list_portfolios(db: Session = Depends(get_db)):
    """List all portfolios (lightweight, no real-time prices)"""
    service = PortfolioService(db)
    portfolios = service.get_all_portfolios()
    # Return basic info without fetching stock prices
    return [PortfolioResponse(
        id=p.id,
        name=p.name,
        total_value=None,
        total_cost=None,
        total_gain_loss=None,
        total_gain_loss_percent=None,
        holdings_count=len(p.holdings),
        created_at=p.created_at,
        updated_at=p.updated_at
    ) for p in portfolios]


@router.get("/{portfolio_id}", response_model=PortfolioDetail)
async def get_portfolio(portfolio_id: int, db: Session = Depends(get_db)):
    """Get portfolio details with holdings and transactions"""
    service = PortfolioService(db)
    portfolio = service.get_portfolio_detail(portfolio_id)
    
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    
    return portfolio


@router.delete("/{portfolio_id}")
async def delete_portfolio(portfolio_id: int, db: Session = Depends(get_db)):
    """Delete a portfolio"""
    service = PortfolioService(db)
    success = service.delete_portfolio(portfolio_id)
    
    if not success:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    
    return {"message": "Portfolio deleted successfully"}


@router.post("/{portfolio_id}/transactions", response_model=TransactionResponse)
async def add_transaction(
    portfolio_id: int,
    transaction: TransactionCreate,
    db: Session = Depends(get_db)
):
    """Add a buy/sell transaction to portfolio"""
    service = PortfolioService(db)
    
    # Verify portfolio exists
    portfolio = service.get_portfolio(portfolio_id)
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    
    # Validate transaction
    if transaction.transaction_type.lower() not in ["buy", "sell"]:
        raise HTTPException(status_code=400, detail="Transaction type must be 'buy' or 'sell'")
    
    if transaction.shares <= 0:
        raise HTTPException(status_code=400, detail="Shares must be positive")
    
    if transaction.price <= 0:
        raise HTTPException(status_code=400, detail="Price must be positive")
    
    # Validate sell transactions
    if transaction.transaction_type.lower() == "sell":
        holdings = service.get_holdings(portfolio_id)
        holding = next((h for h in holdings if h.symbol == transaction.symbol.upper()), None)
        if not holding or holding.shares < transaction.shares:
            available = holding.shares if holding else 0
            raise HTTPException(
                status_code=400, 
                detail=f"Cannot sell {transaction.shares} shares of {transaction.symbol}. Only {available} shares available."
            )
    
    db_transaction = service.add_transaction(portfolio_id, transaction)
    return TransactionResponse.from_orm(db_transaction)


@router.get("/{portfolio_id}/holdings", response_model=List[HoldingResponse])
async def get_holdings(portfolio_id: int, db: Session = Depends(get_db)):
    """Get all holdings in portfolio"""
    service = PortfolioService(db)
    
    # Verify portfolio exists
    portfolio = service.get_portfolio(portfolio_id)
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    
    return service.get_holdings(portfolio_id)


@router.get("/{portfolio_id}/transactions", response_model=List[TransactionResponse])
async def get_transactions(
    portfolio_id: int,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """Get transaction history for portfolio"""
    service = PortfolioService(db)
    
    # Verify portfolio exists
    portfolio = service.get_portfolio(portfolio_id)
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    
    transactions = service.get_transactions(portfolio_id, limit)
    return [TransactionResponse.from_orm(t) for t in transactions]
