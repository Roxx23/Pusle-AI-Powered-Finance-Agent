# 🚀 Pulse — AI-Powered Finance Assistant

> A full-stack AI finance assistant that gives retail investors real-time stock data, aggregated news, AI-generated summaries, portfolio tracking, investment thesis monitoring, and automated risk/catalyst detection — all powered by **LLaMA 3.3-70B via Groq**.

![Python](https://img.shields.io/badge/Python-3.9+-blue?style=flat-square&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green?style=flat-square&logo=fastapi)
![React](https://img.shields.io/badge/React-18-blue?style=flat-square&logo=react)
![TypeScript](https://img.shields.io/badge/TypeScript-5.3-blue?style=flat-square&logo=typescript)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

---

## 📸 Features at a Glance

| Feature | Description |
|---|---|
| 📈 **Real-Time Stock Data** | Live quotes, P/E ratio, 52-week high/low, market cap via Finnhub + yfinance |
| 📰 **News Aggregation** | Financial news from NewsAPI & Finnhub with 30-min caching |
| 🤖 **AI Summaries** | Plain-English news analysis via LLaMA 3.3-70B (Groq) |
| 💼 **Portfolio Tracking** | Add buy/sell transactions, track holdings, view real-time P&L |
| 📝 **Investment Thesis** | Write and monitor investment theses — AI checks if they're still valid |
| ⚠️ **Risk Detection** | AI scans news and detects risks by category and severity |
| ⚡ **Catalyst Detection** | Identifies upcoming events (earnings, product launches, M&A) that could move a stock |

---

## 🛠️ Tech Stack

### Backend
| Tool | Purpose |
|---|---|
| **FastAPI** | REST API framework with auto Swagger docs |
| **SQLAlchemy** | ORM for database models and queries |
| **SQLite** | Local database for caching + persistent data |
| **Groq API** | LLM inference (LLaMA 3.3-70B) for AI features |
| **yfinance** | Stock data fallback |
| **Finnhub API** | Primary stock quotes + company news |
| **NewsAPI** | Aggregated financial news |
| **Pydantic** | Request/response validation and schemas |
| **ThreadPoolExecutor** | Parallel stock price fetching for portfolio P&L |

### Frontend
| Tool | Purpose |
|---|---|
| **React 18** | UI library |
| **TypeScript 5.3** | Static type safety |
| **Vite 5** | Fast development server and bundler |
| **Tailwind CSS 3** | Utility-first styling |
| **React Router v6** | Client-side routing |
| **Axios** | HTTP client with service layer |
| **Lucide React** | Icon library |

---

## 📂 Project Structure

```
financeAgent/
├── backend/
│   ├── app/
│   │   ├── main.py                      # FastAPI app entry point
│   │   ├── config.py                    # Settings via pydantic-settings
│   │   ├── database.py                  # SQLAlchemy models + DB init
│   │   ├── models/
│   │   │   └── schemas.py               # Pydantic request/response schemas
│   │   ├── routes/
│   │   │   ├── stocks.py                # /stocks endpoints
│   │   │   ├── news.py                  # /news endpoints
│   │   │   ├── ai.py                    # /ai endpoints
│   │   │   ├── portfolio.py             # /portfolio endpoints
│   │   │   ├── thesis.py                # /thesis endpoints
│   │   │   └── risk_catalyst.py         # /risks + /catalysts endpoints
│   │   ├── services/
│   │   │   ├── stock_service.py         # Stock data logic + caching
│   │   │   ├── news_service.py          # News aggregation + caching
│   │   │   ├── ai_service.py            # Groq LLM integration
│   │   │   ├── portfolio_service.py     # Portfolio + P&L logic
│   │   │   ├── thesis_service.py        # Thesis health monitoring
│   │   │   ├── risk_detection_service.py    # AI risk extraction
│   │   │   ├── catalyst_detection_service.py # AI catalyst extraction
│   │   │   └── mock_data.py             # Fallback mock data
│   │   └── utils/
│   ├── requirements.txt
│   ├── .env.example
│   └── .env                             # ← YOU CREATE THIS (not committed)
│
├── frontend/
│   ├── src/
│   │   ├── App.tsx
│   │   ├── main.tsx
│   │   ├── types.ts                     # Shared TypeScript types
│   │   ├── risk-types.ts
│   │   ├── catalyst-types.ts
│   │   ├── thesis-types.ts
│   │   ├── portfolio-types.ts
│   │   ├── components/                  # Reusable UI components
│   │   │   ├── StockCard.tsx
│   │   │   ├── NewsCard.tsx
│   │   │   ├── AISummaryCard.tsx
│   │   │   ├── RisksTab.tsx
│   │   │   ├── CatalystsTab.tsx
│   │   │   ├── ThesesTab.tsx
│   │   │   └── ...
│   │   ├── pages/
│   │   │   ├── HomePage.tsx
│   │   │   ├── StockPage.tsx
│   │   │   └── PortfolioPage.tsx
│   │   └── services/                    # Axios API service layer
│   │       ├── api.ts
│   │       ├── portfolioApi.ts
│   │       ├── thesisApi.ts
│   │       └── riskCatalystApi.ts
│   ├── package.json
│   ├── tailwind.config.js
│   ├── vite.config.ts
│   ├── tsconfig.json
│   ├── .env.example
│   └── .env                             # ← YOU CREATE THIS (not committed)
│
├── database/
│   └── pulse.db                         # Auto-generated SQLite DB (not committed)
│
└── README.md
```

---

## ⚙️ Setup & Installation

### Prerequisites
- Python **3.9+**
- Node.js **18+**
- npm or yarn

### Step 1 — Clone the Repository

```bash
git clone https://github.com/your-username/pulse-finance.git
cd pulse-finance
```

### Step 2 — Backend Setup

```bash
cd backend

# Create and activate virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create your environment file
copy .env.example .env       # Windows
cp .env.example .env         # Mac/Linux

# Edit .env and fill in your API keys (see below)
```

### Step 3 — Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Create your environment file
copy .env.example .env       # Windows
cp .env.example .env         # Mac/Linux
```

---

## 🔑 API Keys Required

| Key | Where to Get | Free Tier |
|---|---|---|
| `GROQ_API_KEY` | [console.groq.com](https://console.groq.com) | ✅ Free |
| `NEWS_API_KEY` | [newsapi.org](https://newsapi.org) | ✅ 100 req/day |
| `FINNHUB_API_KEY` | [finnhub.io](https://finnhub.io) | ✅ 60 req/min |

Your `backend/.env` should look like:

```env
GROQ_API_KEY=your_groq_key_here
NEWS_API_KEY=your_newsapi_key_here
FINNHUB_API_KEY=your_finnhub_key_here
DATABASE_URL=sqlite:///./database/pulse.db
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
```

---

## ▶️ Running the Application

**Terminal 1 — Start the Backend:**

```bash
cd backend
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac/Linux

uvicorn app.main:app --reload
```

Backend: [http://localhost:8000](http://localhost:8000)
Swagger Docs: [http://localhost:8000/docs](http://localhost:8000/docs)

**Terminal 2 — Start the Frontend:**

```bash
cd frontend
npm run dev
```

Frontend: [http://localhost:5173](http://localhost:5173)

---

## 📡 API Endpoints

### Stocks
| Method | Endpoint | Description |
|---|---|---|
| GET | `/stocks/{symbol}` | Full stock data with caching |
| GET | `/stocks/{symbol}/quote` | Real-time quote only |

### News
| Method | Endpoint | Description |
|---|---|---|
| GET | `/news?query={symbol}&limit=20` | Aggregated news articles |

### AI
| Method | Endpoint | Description |
|---|---|---|
| GET | `/ai/summarize-news?symbol={symbol}` | AI news summary |
| POST | `/ai/summarize` | Summarize custom text |

### Portfolio
| Method | Endpoint | Description |
|---|---|---|
| GET | `/portfolio` | List all portfolios |
| POST | `/portfolio` | Create portfolio |
| GET | `/portfolio/{id}` | Portfolio with holdings + P&L |
| POST | `/portfolio/{id}/transactions` | Add buy/sell transaction |

### Thesis
| Method | Endpoint | Description |
|---|---|---|
| POST | `/portfolio/{id}/thesis` | Create/update investment thesis |
| GET | `/portfolio/{id}/thesis/{symbol}/health` | AI health check of thesis |

### Risk & Catalyst Detection
| Method | Endpoint | Description |
|---|---|---|
| POST | `/portfolio/{id}/scan` | Trigger AI risk + catalyst scan |
| GET | `/portfolio/{id}/risks` | Get detected risks |
| GET | `/portfolio/{id}/catalysts` | Get detected catalysts |
| PATCH | `/portfolio/{id}/risks/{risk_id}/resolve` | Mark risk as resolved |

---

## 🧠 How the AI Features Work

### AI News Summary
Fetches up to 10 recent articles → sends to LLaMA 3.3-70B with a prompt requesting a JSON response containing: summary, key points, sentiment (bullish/bearish/neutral), risks, and opportunities.

### Thesis Health Check
User writes an investment thesis for a stock (e.g., "I own NVDA because AI chip demand will 5x"). The system fetches recent news and sends both the thesis and news to the LLM. The model returns a health score (0–100) and status: `valid`, `watch`, or `challenged`.

### Risk Detection
AI reads recent news for a portfolio holding and extracts specific risks, classifying each by:
- **Category**: regulatory | competitive | macro | operational | financial
- **Severity**: low | medium | high | critical

### Catalyst Detection
AI identifies upcoming events that could move the stock price:
- **Types**: earnings | product_launch | acquisition | regulatory_approval | partnership
- Includes expected event date if mentioned in the news.

---

## 🔄 Caching Strategy

| Data | TTL | Why |
|---|---|---|
| Stock quotes | 60 seconds | Prices change frequently |
| News articles | 30 minutes | News updates less often |

Cached in SQLite (`CachedStock`, `CachedNews` tables). Stale cache is automatically replaced on next request.

---

## 🚦 Roadmap

### ✅ Phase 1 — Core (Complete)
- Real-time stock data
- News aggregation
- AI summaries

### ✅ Phase 2 — Portfolio (Complete)
- Holdings tracking
- Buy/sell transactions
- Real-time P&L with parallel price fetching

### ✅ Phase 3 — Intelligence (Complete)
- Investment thesis monitoring
- AI risk detection
- AI catalyst detection

### 🔜 Phase 4 — Future
- [ ] Portfolio performance charts over time
- [ ] Benchmark comparison (vs S&P 500)
- [ ] Email/push alerts for critical risks
- [ ] Multi-user support with authentication
- [ ] Mobile-responsive improvements

---

## ⚠️ Disclaimer

This tool is for **informational purposes only**. It is **not financial advice**. Always do your own research before making investment decisions. Past performance is not indicative of future results.

---

## 📝 License

MIT License — free for personal and commercial use.

---

## 🙏 Acknowledgments

- [Groq](https://groq.com) — Ultra-fast LLM inference
- [Meta LLaMA](https://ai.meta.com/llama/) — Open-weight language model
- [Finnhub](https://finnhub.io) — Stock market data
- [NewsAPI](https://newsapi.org) — News aggregation
- [yfinance](https://github.com/ranaroussi/yfinance) — Yahoo Finance data
- [FastAPI](https://fastapi.tiangolo.com) & [React](https://react.dev) communities

---

*Built with ❤️ for retail investors who deserve the same tools as Wall Street.*
