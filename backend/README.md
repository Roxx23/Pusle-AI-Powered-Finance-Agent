# Pulse Backend

AI-powered finance assistant backend built with FastAPI.

## Setup

1. **Create virtual environment:**
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Configure environment:**
```bash
copy .env.example .env
# Edit .env and add your API keys
```

4. **Run the server:**
```bash
uvicorn app.main:app --reload
```

Or simply:
```bash
python -m app.main
```

## API Documentation

Once running, visit:
- **API Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Keys Required

### Groq API (Required for AI summaries)
1. Sign up at https://console.groq.com
2. Create an API key
3. Add to `.env`: `GROQ_API_KEY=your_key_here`

### NewsAPI (Required for news)
1. Sign up at https://newsapi.org
2. Get free API key (100 requests/day)
3. Add to `.env`: `NEWS_API_KEY=your_key_here`

### Finnhub (Optional - backup news source)
1. Sign up at https://finnhub.io
2. Get free API key
3. Add to `.env`: `FINNHUB_API_KEY=your_key_here`

## Main Endpoints

### Stock Data
- `GET /stocks/{symbol}` - Comprehensive stock data
- `GET /stocks/{symbol}/quote` - Real-time quote

### News
- `GET /news?query={symbol}&limit=20` - News articles

### AI Analysis
- `GET /ai/summarize-news?symbol={symbol}` - AI summary of news
- `POST /ai/summarize` - Summarize custom text

## Features

✅ Real-time stock data via yfinance
✅ News aggregation from multiple sources
✅ AI-powered summaries with Groq
✅ Intelligent caching to reduce API calls
✅ CORS enabled for frontend integration
✅ SQLite database for caching
✅ Comprehensive API documentation

## Project Structure

```
backend/
├── app/
│   ├── main.py           # FastAPI application
│   ├── config.py         # Configuration
│   ├── database.py       # Database models
│   ├── models/
│   │   └── schemas.py    # Pydantic models
│   ├── services/
│   │   ├── stock_service.py
│   │   ├── news_service.py
│   │   └── ai_service.py
│   └── routes/
│       ├── stocks.py
│       ├── news.py
│       └── ai.py
├── requirements.txt
└── .env
```
