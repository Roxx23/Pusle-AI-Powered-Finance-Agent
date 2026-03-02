import yfinance as yf
from typing import Optional, Dict
from app.models.schemas import StockQuote, StockData
import json
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.database import CachedStock
from app.config import settings
import time
import requests
from app.services.mock_data import get_mock_quote, get_mock_data


class StockService:
    def __init__(self, db: Session):
        self.db = db
        self.use_mock = False  # Set to True to use mock data
    
    def get_stock_quote(self, symbol: str) -> Optional[StockQuote]:
        """Get real-time stock quote with Finnhub as primary source"""
        
        # Use mock data if enabled
        if self.use_mock:
            return get_mock_quote(symbol)
        
        # Method 1: Try Finnhub first (more reliable, generous free tier)
        if settings.finnhub_api_key:
            try:
                # Get quote data
                quote_url = f"https://finnhub.io/api/v1/quote?symbol={symbol}&token={settings.finnhub_api_key}"
                quote_response = requests.get(quote_url, timeout=5)
                
                if quote_response.status_code == 200:
                    quote_data = quote_response.json()
                    
                    if quote_data.get('c') and quote_data.get('c') > 0:  # current price exists
                        # Get company profile for name and other info
                        profile_url = f"https://finnhub.io/api/v1/stock/profile2?symbol={symbol}&token={settings.finnhub_api_key}"
                        profile_response = requests.get(profile_url, timeout=5)
                        profile_data = profile_response.json() if profile_response.status_code == 200 else {}
                        
                        # Get basic financials
                        metrics_url = f"https://finnhub.io/api/v1/stock/metric?symbol={symbol}&metric=all&token={settings.finnhub_api_key}"
                        metrics_response = requests.get(metrics_url, timeout=5)
                        metrics_data = metrics_response.json().get('metric', {}) if metrics_response.status_code == 200 else {}
                        
                        return StockQuote(
                            symbol=symbol.upper(),
                            name=profile_data.get('name', symbol.upper()),
                            price=quote_data['c'],  # current price
                            change=quote_data['d'],  # change
                            change_percent=quote_data['dp'],  # change percent
                            volume=None,  # Finnhub quote doesn't include volume
                            market_cap=profile_data.get('marketCapitalization', None) * 1000000 if profile_data.get('marketCapitalization') else None,
                            pe_ratio=metrics_data.get('peBasicExclExtraTTM'),
                            dividend_yield=metrics_data.get('dividendYieldIndicatedAnnual'),
                            fifty_two_week_high=metrics_data.get('52WeekHigh'),
                            fifty_two_week_low=metrics_data.get('52WeekLow')
                        )
            except Exception as e:
                print(f"Finnhub failed for {symbol}: {e}")
        
        # Method 2: Try yfinance as fallback
        try:
            import pandas as pd
            data = yf.download(symbol, period="5d", progress=False)
            
            if not data.empty:
                current_price = float(data['Close'].iloc[-1])
                prev_close = float(data['Close'].iloc[-2]) if len(data) > 1 else float(data['Open'].iloc[0])
                change = current_price - prev_close
                change_percent = (change / prev_close) * 100
                volume = int(data['Volume'].iloc[-1]) if 'Volume' in data else None
                
                return StockQuote(
                    symbol=symbol.upper(),
                    name=symbol.upper(),
                    price=current_price,
                    change=change,
                    change_percent=change_percent,
                    volume=volume,
                    market_cap=None,
                    pe_ratio=None,
                    dividend_yield=None,
                    fifty_two_week_high=None,
                    fifty_two_week_low=None
                )
        except Exception as e:
            print(f"yfinance download failed for {symbol}: {e}")
        
        # Method 3: Fallback to mock data for common symbols
        print(f"All methods failed for {symbol} - using mock data fallback")
        return get_mock_quote(symbol)
    
    def get_stock_data(self, symbol: str) -> Optional[StockData]:
        """Get comprehensive stock data with caching"""
        cached = self._get_cached_stock(symbol)
        if cached:
            return StockData(**json.loads(cached.data))
        
        # Use mock data if enabled
        if self.use_mock:
            return get_mock_data(symbol)
        
        try:
            quote = self.get_stock_quote(symbol)
            if not quote:
                return None
            
            # Try to get additional info from Finnhub
            about = None
            sector = None
            industry = None
            
            if settings.finnhub_api_key:
                try:
                    # Get company profile
                    profile_url = f"https://finnhub.io/api/v1/stock/profile2?symbol={symbol}&token={settings.finnhub_api_key}"
                    profile_response = requests.get(profile_url, timeout=5)
                    
                    if profile_response.status_code == 200:
                        profile_data = profile_response.json()
                        about = profile_data.get('description')
                        industry = profile_data.get('finnhubIndustry')
                        # Finnhub doesn't have sector, try to map from industry
                except Exception as e:
                    print(f"Error fetching Finnhub profile for {symbol}: {e}")
            
            # Fallback to yfinance for additional details if needed
            if not about:
                try:
                    ticker = yf.Ticker(symbol)
                    info = ticker.info
                    if info:
                        about = info.get('longBusinessSummary')
                        sector = info.get('sector')
                        industry = industry or info.get('industry')
                except:
                    # Use mock data for common symbols
                    mock = get_mock_data(symbol)
                    if mock:
                        about = mock.about
                        sector = mock.sector
                        industry = mock.industry or industry
            
            stock_data = StockData(
                symbol=symbol.upper(),
                name=quote.name,
                quote=quote,
                about=about,
                sector=sector,
                industry=industry
            )
            
            self._cache_stock(symbol, stock_data)
            return stock_data
            
        except Exception as e:
            print(f"Error fetching stock data for {symbol}: {e}")
            return get_mock_data(symbol)  # Final fallback
    
    def _get_cached_stock(self, symbol: str) -> Optional[CachedStock]:
        """Get cached stock data if fresh"""
        cached = self.db.query(CachedStock).filter(
            CachedStock.symbol == symbol.upper()
        ).first()
        
        if cached:
            age = (datetime.utcnow() - cached.cached_at).total_seconds()
            if age < settings.stock_cache_ttl:
                return cached
        
        return None
    
    def _cache_stock(self, symbol: str, data: StockData):
        """Cache stock data"""
        cached = self.db.query(CachedStock).filter(
            CachedStock.symbol == symbol.upper()
        ).first()
        
        data_json = data.model_dump_json()
        
        if cached:
            cached.data = data_json
            cached.cached_at = datetime.utcnow()
        else:
            cached = CachedStock(
                symbol=symbol.upper(),
                data=data_json,
                cached_at=datetime.utcnow()
            )
            self.db.add(cached)
        
        self.db.commit()
