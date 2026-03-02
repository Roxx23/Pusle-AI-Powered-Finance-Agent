from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

from app.database import get_db, Portfolio
from app.services.risk_detection_service import RiskDetectionService
from app.services.catalyst_detection_service import CatalystDetectionService
from app.services.portfolio_service import PortfolioService
from app.models.schemas import RiskResponse, CatalystResponse, ScanResult

router = APIRouter(prefix="/portfolio", tags=["risks-catalysts"])


# Risk endpoints
@router.get("/{portfolio_id}/risks", response_model=List[RiskResponse])
def list_risks(
    portfolio_id: int,
    symbol: str = None,
    include_resolved: bool = False,
    db: Session = Depends(get_db)
):
    """List all risks for a portfolio or specific symbol"""
    # Verify portfolio exists
    portfolio = db.query(Portfolio).filter(Portfolio.id == portfolio_id).first()
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    
    service = RiskDetectionService(db)
    return service.get_risks(portfolio_id, symbol, include_resolved)


@router.post("/{portfolio_id}/risks/{symbol}/scan", response_model=List[RiskResponse])
def scan_risks(
    portfolio_id: int,
    symbol: str,
    db: Session = Depends(get_db)
):
    """Scan news for risks for a specific symbol"""
    # Verify portfolio exists
    portfolio = db.query(Portfolio).filter(Portfolio.id == portfolio_id).first()
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    
    service = RiskDetectionService(db)
    return service.analyze_risks(portfolio_id, symbol)


@router.post("/risks/{risk_id}/resolve", response_model=RiskResponse)
def resolve_risk(
    risk_id: int,
    db: Session = Depends(get_db)
):
    """Mark a risk as resolved"""
    service = RiskDetectionService(db)
    try:
        return service.resolve_risk(risk_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


# Catalyst endpoints
@router.get("/{portfolio_id}/catalysts", response_model=List[CatalystResponse])
def list_catalysts(
    portfolio_id: int,
    symbol: str = None,
    db: Session = Depends(get_db)
):
    """List all catalysts for a portfolio or specific symbol"""
    # Verify portfolio exists
    portfolio = db.query(Portfolio).filter(Portfolio.id == portfolio_id).first()
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    
    service = CatalystDetectionService(db)
    return service.get_catalysts(portfolio_id, symbol)


@router.post("/{portfolio_id}/catalysts/{symbol}/scan", response_model=List[CatalystResponse])
def scan_catalysts(
    portfolio_id: int,
    symbol: str,
    db: Session = Depends(get_db)
):
    """Scan news for catalysts for a specific symbol"""
    # Verify portfolio exists
    portfolio = db.query(Portfolio).filter(Portfolio.id == portfolio_id).first()
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    
    service = CatalystDetectionService(db)
    return service.extract_catalysts(portfolio_id, symbol)


@router.delete("/catalysts/{catalyst_id}")
def delete_catalyst(
    catalyst_id: int,
    db: Session = Depends(get_db)
):
    """Delete a catalyst"""
    service = CatalystDetectionService(db)
    if service.delete_catalyst(catalyst_id):
        return {"message": "Catalyst deleted"}
    else:
        raise HTTPException(status_code=404, detail="Catalyst not found")


# Combined scan endpoint
@router.post("/{portfolio_id}/scan", response_model=ScanResult)
def scan_portfolio(
    portfolio_id: int,
    db: Session = Depends(get_db)
):
    """Scan all holdings in portfolio for risks and catalysts"""
    # Verify portfolio exists
    portfolio = db.query(Portfolio).filter(Portfolio.id == portfolio_id).first()
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    
    # Get all holdings
    portfolio_service = PortfolioService(db)
    holdings = portfolio_service.get_holdings(portfolio_id)
    
    if not holdings:
        return ScanResult(
            portfolio_id=portfolio_id,
            risks_detected=0,
            catalysts_detected=0,
            symbols_scanned=[],
            scanned_at=datetime.utcnow()
        )
    
    # Scan each holding
    risk_service = RiskDetectionService(db)
    catalyst_service = CatalystDetectionService(db)
    
    total_risks = 0
    total_catalysts = 0
    symbols_scanned = []
    
    for holding in holdings:
        try:
            symbol = holding["symbol"]
            symbols_scanned.append(symbol)
            
            # Scan for risks
            risks = risk_service.analyze_risks(portfolio_id, symbol)
            total_risks += len(risks)
            
            # Scan for catalysts
            catalysts = catalyst_service.extract_catalysts(portfolio_id, symbol)
            total_catalysts += len(catalysts)
        except Exception as e:
            print(f"[SCAN ERROR] Failed to scan {holding.get('symbol', 'unknown')}: {e}")
            import traceback
            traceback.print_exc()
    
    return ScanResult(
        portfolio_id=portfolio_id,
        risks_detected=total_risks,
        catalysts_detected=total_catalysts,
        symbols_scanned=symbols_scanned,
        scanned_at=datetime.utcnow()
    )
