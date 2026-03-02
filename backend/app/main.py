from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.database import init_db
from app.routes import stocks, news, ai, portfolio, thesis, risk_catalyst

# Initialize database
init_db()

# Create FastAPI app
app = FastAPI(
    title="Pulse Finance API",
    description="AI-powered finance assistant API with portfolio tracking, thesis monitoring, and risk/catalyst detection",
    version="3.1.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(stocks.router)
app.include_router(news.router)
app.include_router(ai.router)
app.include_router(portfolio.router)
app.include_router(thesis.router)
app.include_router(risk_catalyst.router)


@app.get("/")
async def root():
    return {
        "name": "Pulse Finance API",
        "version": "3.1.0",
        "status": "running",
        "features": ["stocks", "news", "ai", "portfolio", "thesis", "risk-detection", "catalyst-detection"],
        "endpoints": {
            "stocks": "/stocks/{symbol}",
            "quote": "/stocks/{symbol}/quote",
            "news": "/news?query={symbol}",
            "ai_summary": "/ai/summarize-news?symbol={symbol}",
            "portfolio": "/portfolio",
            "thesis": "/portfolio/{id}/thesis",
            "risks": "/portfolio/{id}/risks",
            "catalysts": "/portfolio/{id}/catalysts",
            "scan": "/portfolio/{id}/scan",
            "docs": "/docs"
        }
    }


@app.get("/health")
async def health():
    return {"status": "healthy", "version": "3.0.0"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=True
    )
