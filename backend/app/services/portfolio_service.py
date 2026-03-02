from sqlalchemy.orm import Session
from app.database import Portfolio, Holding, Transaction
from app.models.schemas import (
    PortfolioCreate, PortfolioResponse, PortfolioDetail,
    TransactionCreate, TransactionResponse, HoldingResponse
)
from app.services.stock_service import StockService
from typing import List, Optional
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor


class PortfolioService:
    def __init__(self, db: Session):
        self.db = db
        self.stock_service = StockService(db)
    
    def create_portfolio(self, portfolio: PortfolioCreate) -> Portfolio:
        """Create a new portfolio"""
        db_portfolio = Portfolio(name=portfolio.name)
        self.db.add(db_portfolio)
        self.db.commit()
        self.db.refresh(db_portfolio)
        return db_portfolio
    
    def get_portfolio(self, portfolio_id: int) -> Optional[Portfolio]:
        """Get portfolio by ID"""
        return self.db.query(Portfolio).filter(Portfolio.id == portfolio_id).first()
    
    def get_all_portfolios(self) -> List[Portfolio]:
        """Get all portfolios"""
        return self.db.query(Portfolio).all()
    
    def delete_portfolio(self, portfolio_id: int) -> bool:
        """Delete a portfolio"""
        portfolio = self.get_portfolio(portfolio_id)
        if portfolio:
            self.db.delete(portfolio)
            self.db.commit()
            return True
        return False
    
    def add_transaction(self, portfolio_id: int, transaction: TransactionCreate) -> Transaction:
        """Add a buy/sell transaction and update holdings"""
        # Create transaction
        total = transaction.shares * transaction.price
        db_transaction = Transaction(
            portfolio_id=portfolio_id,
            symbol=transaction.symbol.upper(),
            transaction_type=transaction.transaction_type.lower(),
            shares=transaction.shares,
            price=transaction.price,
            total=total,
            date=transaction.date or datetime.utcnow(),
            notes=transaction.notes
        )
        self.db.add(db_transaction)
        
        # Update or create holding
        holding = self.db.query(Holding).filter(
            Holding.portfolio_id == portfolio_id,
            Holding.symbol == transaction.symbol.upper()
        ).first()
        
        if transaction.transaction_type.lower() == "buy":
            if holding:
                # Update existing holding
                total_cost = (holding.shares * holding.average_cost) + total
                holding.shares += transaction.shares
                holding.average_cost = total_cost / holding.shares
            else:
                # Create new holding
                holding = Holding(
                    portfolio_id=portfolio_id,
                    symbol=transaction.symbol.upper(),
                    shares=transaction.shares,
                    average_cost=transaction.price
                )
                self.db.add(holding)
        
        elif transaction.transaction_type.lower() == "sell":
            if holding:
                holding.shares -= transaction.shares
                if holding.shares <= 0:
                    self.db.delete(holding)
        
        self.db.commit()
        self.db.refresh(db_transaction)
        return db_transaction
    
    def get_holdings(self, portfolio_id: int) -> List[HoldingResponse]:
        """Get all holdings with current prices and P&L (optimized with parallel fetching)"""
        holdings = self.db.query(Holding).filter(
            Holding.portfolio_id == portfolio_id
        ).all()
        
        if not holdings:
            return []
        
        # Fetch all stock prices in parallel using ThreadPoolExecutor
        def fetch_price(symbol: str):
            quote = self.stock_service.get_stock_quote(symbol)
            return quote.price if quote else None
        
        with ThreadPoolExecutor(max_workers=10) as executor:
            prices = list(executor.map(fetch_price, [h.symbol for h in holdings]))
        
        # Build response with fetched prices
        result = []
        for holding, current_price in zip(holdings, prices):
            # Calculate metrics
            total_cost = holding.shares * holding.average_cost
            market_value = holding.shares * current_price if current_price else None
            gain_loss = market_value - total_cost if market_value else None
            gain_loss_percent = (gain_loss / total_cost * 100) if gain_loss and total_cost else None
            
            result.append(HoldingResponse(
                id=holding.id,
                symbol=holding.symbol,
                shares=holding.shares,
                average_cost=holding.average_cost,
                current_price=current_price,
                market_value=market_value,
                total_cost=total_cost,
                gain_loss=gain_loss,
                gain_loss_percent=gain_loss_percent
            ))
        
        return result
    
    def get_transactions(self, portfolio_id: int, limit: int = 50) -> List[Transaction]:
        """Get recent transactions"""
        return self.db.query(Transaction).filter(
            Transaction.portfolio_id == portfolio_id
        ).order_by(Transaction.date.desc()).limit(limit).all()
    
    def get_portfolio_summary(self, portfolio_id: int) -> PortfolioResponse:
        """Get portfolio summary with totals"""
        portfolio = self.get_portfolio(portfolio_id)
        if not portfolio:
            return None
        
        holdings = self.get_holdings(portfolio_id)
        
        # Calculate totals
        total_value = sum(h.market_value for h in holdings if h.market_value)
        total_cost = sum(h.total_cost for h in holdings if h.total_cost)
        total_gain_loss = total_value - total_cost if total_value and total_cost else None
        total_gain_loss_percent = (total_gain_loss / total_cost * 100) if total_gain_loss and total_cost else None
        
        return PortfolioResponse(
            id=portfolio.id,
            name=portfolio.name,
            total_value=total_value,
            total_cost=total_cost,
            total_gain_loss=total_gain_loss,
            total_gain_loss_percent=total_gain_loss_percent,
            holdings_count=len(holdings),
            created_at=portfolio.created_at,
            updated_at=portfolio.updated_at
        )
    
    def get_portfolio_detail(self, portfolio_id: int) -> Optional[PortfolioDetail]:
        """Get complete portfolio details"""
        portfolio = self.get_portfolio(portfolio_id)
        if not portfolio:
            return None
        
        holdings = self.get_holdings(portfolio_id)
        transactions = self.get_transactions(portfolio_id, limit=10)
        
        # Calculate totals
        total_value = sum(h.market_value for h in holdings if h.market_value) or 0
        total_cost = sum(h.total_cost for h in holdings if h.total_cost) or 0
        total_gain_loss = total_value - total_cost if total_value and total_cost else 0
        total_gain_loss_percent = (total_gain_loss / total_cost * 100) if total_gain_loss and total_cost else 0
        
        return PortfolioDetail(
            id=portfolio.id,
            name=portfolio.name,
            holdings=holdings,
            recent_transactions=[TransactionResponse.from_orm(t) for t in transactions],
            total_value=total_value,
            total_cost=total_cost,
            total_gain_loss=total_gain_loss,
            total_gain_loss_percent=total_gain_loss_percent,
            created_at=portfolio.created_at,
            updated_at=portfolio.updated_at
        )
