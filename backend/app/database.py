from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text, Float, ForeignKey, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
from app.config import settings
import os

# Ensure database directory exists
if "sqlite" in settings.database_url:
    db_path = settings.database_url.replace("sqlite:///", "")
    db_dir = os.path.dirname(db_path)
    if db_dir and not os.path.exists(db_dir):
        os.makedirs(db_dir, exist_ok=True)

engine = create_engine(
    settings.database_url,
    connect_args={"check_same_thread": False} if "sqlite" in settings.database_url else {}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class CachedStock(Base):
    __tablename__ = "cached_stocks"
    
    id = Column(Integer, primary_key=True, index=True)
    symbol = Column(String, unique=True, index=True)
    data = Column(Text)
    cached_at = Column(DateTime, default=datetime.utcnow)


class CachedNews(Base):
    __tablename__ = "cached_news"
    
    id = Column(Integer, primary_key=True, index=True)
    query = Column(String, index=True)
    data = Column(Text)
    cached_at = Column(DateTime, default=datetime.utcnow)


# Phase 2: Portfolio Models
class Portfolio(Base):
    __tablename__ = "portfolios"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, default="My Portfolio")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    holdings = relationship("Holding", back_populates="portfolio", cascade="all, delete-orphan")
    transactions = relationship("Transaction", back_populates="portfolio", cascade="all, delete-orphan")
    theses = relationship("Thesis", back_populates="portfolio", cascade="all, delete-orphan")
    risks = relationship("Risk", back_populates="portfolio", cascade="all, delete-orphan")
    catalysts = relationship("Catalyst", back_populates="portfolio", cascade="all, delete-orphan")


class Holding(Base):
    __tablename__ = "holdings"
    
    id = Column(Integer, primary_key=True, index=True)
    portfolio_id = Column(Integer, ForeignKey("portfolios.id"))
    symbol = Column(String, index=True)
    shares = Column(Float)  # Total shares owned
    average_cost = Column(Float)  # Average cost per share
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    portfolio = relationship("Portfolio", back_populates="holdings")


class Transaction(Base):
    __tablename__ = "transactions"
    
    id = Column(Integer, primary_key=True, index=True)
    portfolio_id = Column(Integer, ForeignKey("portfolios.id"))
    symbol = Column(String, index=True)
    transaction_type = Column(String)  # "buy" or "sell"
    shares = Column(Float)
    price = Column(Float)  # Price per share
    total = Column(Float)  # Total transaction value
    date = Column(DateTime, default=datetime.utcnow)
    notes = Column(Text, nullable=True)
    
    # Relationships
    portfolio = relationship("Portfolio", back_populates="transactions")


# Phase 3: Investment Thesis Model
class Thesis(Base):
    __tablename__ = "theses"
    
    id = Column(Integer, primary_key=True, index=True)
    portfolio_id = Column(Integer, ForeignKey("portfolios.id"))
    symbol = Column(String, index=True)
    content = Column(Text)  # Markdown content
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_checked_at = Column(DateTime, nullable=True)
    health_status = Column(String, default="unknown")  # "valid", "watch", "challenged", "unknown"
    health_notes = Column(Text, nullable=True)
    
    # Relationships
    portfolio = relationship("Portfolio", back_populates="theses")


class Risk(Base):
    __tablename__ = "risks"
    
    id = Column(Integer, primary_key=True, index=True)
    portfolio_id = Column(Integer, ForeignKey("portfolios.id"))
    symbol = Column(String, index=True)
    category = Column(String)  # "regulatory", "competitive", "macro", "operational", "financial"
    severity = Column(String)  # "low", "medium", "high", "critical"
    description = Column(Text)
    detected_at = Column(DateTime, default=datetime.utcnow, index=True)
    resolved = Column(Boolean, default=False)
    resolved_at = Column(DateTime, nullable=True)
    
    # Relationships
    portfolio = relationship("Portfolio", back_populates="risks")


class Catalyst(Base):
    __tablename__ = "catalysts"
    
    id = Column(Integer, primary_key=True, index=True)
    portfolio_id = Column(Integer, ForeignKey("portfolios.id"))
    symbol = Column(String, index=True)
    type = Column(String)  # "earnings", "product_launch", "acquisition", "regulatory_approval", "partnership"
    description = Column(Text)
    event_date = Column(DateTime, nullable=True)  # When the catalyst event is expected
    detected_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    # Relationships
    portfolio = relationship("Portfolio", back_populates="catalysts")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    Base.metadata.create_all(bind=engine)
