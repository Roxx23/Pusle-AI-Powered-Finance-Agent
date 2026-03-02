from app.models.schemas import StockQuote, StockData
from typing import Optional

# Mock data for testing when APIs are rate limited
MOCK_STOCKS = {
    "AAPL": {
        "name": "Apple Inc.",
        "price": 178.50,
        "change": 2.30,
        "change_percent": 1.31,
        "volume": 52340000,
        "market_cap": 2800000000000,
        "pe_ratio": 29.5,
        "sector": "Technology",
        "industry": "Consumer Electronics",
        "about": "Apple Inc. designs, manufactures, and markets smartphones, personal computers, tablets, wearables, and accessories worldwide."
    },
    "TSLA": {
        "name": "Tesla, Inc.",
        "price": 242.80,
        "change": -3.20,
        "change_percent": -1.30,
        "volume": 94230000,
        "market_cap": 770000000000,
        "pe_ratio": 65.2,
        "sector": "Consumer Cyclical",
        "industry": "Auto Manufacturers",
        "about": "Tesla, Inc. designs, develops, manufactures, leases, and sells electric vehicles, and energy generation and storage systems."
    },
    "GOOGL": {
        "name": "Alphabet Inc.",
        "price": 141.25,
        "change": 1.80,
        "change_percent": 1.29,
        "volume": 28450000,
        "market_cap": 1750000000000,
        "pe_ratio": 27.8,
        "sector": "Technology",
        "industry": "Internet Content & Information",
        "about": "Alphabet Inc. offers various products and platforms in the United States, Europe, the Middle East, Africa, the Asia-Pacific, Canada, and Latin America."
    },
    "MSFT": {
        "name": "Microsoft Corporation",
        "price": 415.30,
        "change": 5.60,
        "change_percent": 1.37,
        "volume": 22150000,
        "market_cap": 3090000000000,
        "pe_ratio": 36.2,
        "sector": "Technology",
        "industry": "Software",
        "about": "Microsoft Corporation develops and supports software, services, devices and solutions worldwide."
    },
    "META": {
        "name": "Meta Platforms, Inc.",
        "price": 485.20,
        "change": 8.45,
        "change_percent": 1.77,
        "volume": 15420000,
        "market_cap": 1230000000000,
        "pe_ratio": 28.3,
        "sector": "Communication Services",
        "industry": "Internet Content & Information",
        "about": "Meta Platforms, Inc. engages in the development of products that enable people to connect and share with friends and family through mobile devices, personal computers, virtual reality headsets, and wearables worldwide."
    },
    "AMZN": {
        "name": "Amazon.com, Inc.",
        "price": 175.40,
        "change": 2.10,
        "change_percent": 1.21,
        "volume": 41230000,
        "market_cap": 1820000000000,
        "pe_ratio": 52.8,
        "sector": "Consumer Cyclical",
        "industry": "Internet Retail",
        "about": "Amazon.com, Inc. engages in the retail sale of consumer products and subscriptions in North America and internationally."
    },
    "NVDA": {
        "name": "NVIDIA Corporation",
        "price": 875.30,
        "change": 15.60,
        "change_percent": 1.81,
        "volume": 31240000,
        "market_cap": 2160000000000,
        "pe_ratio": 68.5,
        "sector": "Technology",
        "industry": "Semiconductors",
        "about": "NVIDIA Corporation provides graphics, and compute and networking solutions in the United States, Taiwan, China, and internationally."
    },
    "NFLX": {
        "name": "Netflix, Inc.",
        "price": 595.80,
        "change": -4.20,
        "change_percent": -0.70,
        "volume": 3420000,
        "market_cap": 256000000000,
        "pe_ratio": 44.2,
        "sector": "Communication Services",
        "industry": "Entertainment",
        "about": "Netflix, Inc. provides entertainment services. It offers TV series, films, and games across various genres and languages."
    },
    "AMD": {
        "name": "Advanced Micro Devices, Inc.",
        "price": 145.20,
        "change": 3.80,
        "change_percent": 2.69,
        "volume": 62340000,
        "market_cap": 235000000000,
        "pe_ratio": 124.3,
        "sector": "Technology",
        "industry": "Semiconductors",
        "about": "Advanced Micro Devices, Inc. operates as a semiconductor company worldwide."
    },
    "DIS": {
        "name": "The Walt Disney Company",
        "price": 92.40,
        "change": 1.20,
        "change_percent": 1.32,
        "volume": 8420000,
        "market_cap": 168000000000,
        "pe_ratio": 35.6,
        "sector": "Communication Services",
        "industry": "Entertainment",
        "about": "The Walt Disney Company operates as an entertainment company worldwide."
    }
}

def get_mock_quote(symbol: str) -> Optional[StockQuote]:
    """Get mock stock quote for testing"""
    data = MOCK_STOCKS.get(symbol.upper())
    if not data:
        return None
    
    return StockQuote(
        symbol=symbol.upper(),
        name=data["name"],
        price=data["price"],
        change=data["change"],
        change_percent=data["change_percent"],
        volume=data.get("volume"),
        market_cap=data.get("market_cap"),
        pe_ratio=data.get("pe_ratio"),
        dividend_yield=None,
        fifty_two_week_high=None,
        fifty_two_week_low=None
    )

def get_mock_data(symbol: str) -> Optional[StockData]:
    """Get mock stock data for testing"""
    quote = get_mock_quote(symbol)
    if not quote:
        return None
    
    data = MOCK_STOCKS.get(symbol.upper())
    return StockData(
        symbol=symbol.upper(),
        name=data["name"],
        quote=quote,
        about=data.get("about"),
        sector=data.get("sector"),
        industry=data.get("industry")
    )
