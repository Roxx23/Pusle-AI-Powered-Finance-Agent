from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.thesis_service import ThesisService
from app.services.portfolio_service import PortfolioService
from app.models.schemas import (
    ThesisCreate, ThesisUpdate, ThesisResponse, ThesisHealthCheck
)
from typing import List

router = APIRouter(prefix="/portfolio/{portfolio_id}/thesis", tags=["thesis"])


@router.post("", response_model=ThesisResponse)
async def create_or_update_thesis(
    portfolio_id: int,
    thesis: ThesisCreate,
    db: Session = Depends(get_db)
):
    """Create or update investment thesis for a symbol"""
    # Verify portfolio exists
    portfolio_service = PortfolioService(db)
    portfolio = portfolio_service.get_portfolio(portfolio_id)
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    
    thesis_service = ThesisService(db)
    db_thesis = thesis_service.create_or_update_thesis(portfolio_id, thesis)
    return ThesisResponse.from_orm(db_thesis)


@router.get("/{symbol}", response_model=ThesisResponse)
async def get_thesis(
    portfolio_id: int,
    symbol: str,
    db: Session = Depends(get_db)
):
    """Get investment thesis for a specific symbol"""
    thesis_service = ThesisService(db)
    thesis = thesis_service.get_thesis(portfolio_id, symbol)
    
    if not thesis:
        raise HTTPException(status_code=404, detail="Thesis not found")
    
    return ThesisResponse.from_orm(thesis)


@router.get("", response_model=List[ThesisResponse])
async def list_theses(
    portfolio_id: int,
    db: Session = Depends(get_db)
):
    """List all investment theses in portfolio"""
    thesis_service = ThesisService(db)
    theses = thesis_service.list_theses(portfolio_id)
    return [ThesisResponse.from_orm(t) for t in theses]


@router.delete("/{symbol}")
async def delete_thesis(
    portfolio_id: int,
    symbol: str,
    db: Session = Depends(get_db)
):
    """Delete investment thesis"""
    thesis_service = ThesisService(db)
    success = thesis_service.delete_thesis(portfolio_id, symbol)
    
    if not success:
        raise HTTPException(status_code=404, detail="Thesis not found")
    
    return {"message": "Thesis deleted successfully"}


@router.get("/{symbol}/health", response_model=ThesisHealthCheck)
async def check_thesis_health(
    portfolio_id: int,
    symbol: str,
    db: Session = Depends(get_db)
):
    """Check thesis health against recent news"""
    thesis_service = ThesisService(db)
    health_check = thesis_service.check_thesis_health(portfolio_id, symbol)
    return health_check
