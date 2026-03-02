# 🚀 Quick Start Guide - Pulse Finance Assistant

## Phase 1 MVP is Complete! ✅

Your AI-powered finance assistant is ready to run. Follow these steps:

## Step 1: Get API Keys (5 minutes)

### Groq API (Required - Free)
1. Go to https://console.groq.com
2. Sign up (free account)
3. Create an API key
4. Copy the key

### NewsAPI (Required - Free)
1. Go to https://newsapi.org
2. Sign up for free tier (100 requests/day)
3. Get your API key
4. Copy the key

### Finnhub (Optional - Free)
1. Go to https://finnhub.io
2. Sign up for free
3. Get API key (optional backup for news)

## Step 2: Setup Backend

Open a terminal in the project folder:

```bash
cd backend

# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Setup environment
copy .env.example .env
notepad .env  # or use any text editor
```

**Edit .env file and paste your API keys:**
```
GROQ_API_KEY=your_actual_groq_key_here
NEWS_API_KEY=your_actual_newsapi_key_here
```

## Step 3: Setup Frontend

Open a NEW terminal (keep backend terminal open):

```bash
cd frontend

# Install dependencies
npm install

# Setup environment
copy .env.example .env
```

## Step 4: Run the Application

**Terminal 1 (Backend):**
```bash
cd backend
venv\Scripts\activate
uvicorn app.main:app --reload
```

You should see: `Application startup complete` at http://localhost:8000

**Terminal 2 (Frontend):**
```bash
cd frontend
npm run dev
```

You should see: `Local: http://localhost:3000/`

## Step 5: Test It Out! 🎉

1. Open browser to **http://localhost:3000**
2. Search for a stock (try: AAPL, TSLA, GOOGL, MSFT)
3. View:
   - Real-time stock data
   - Latest news articles
   - AI-generated summary and insights
   - Risk and opportunity analysis

## 🔍 What You Can Do Now

✅ Search any US stock by symbol
✅ View real-time prices and key metrics
✅ Read latest financial news
✅ Get AI summaries in plain English
✅ See sentiment analysis (bullish/bearish/neutral)
✅ Identify risks and opportunities

## 📚 API Documentation

Once backend is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🐛 Troubleshooting

### Backend won't start?
- Make sure Python 3.9+ is installed: `python --version`
- Virtual environment activated? Look for `(venv)` in terminal
- API keys set correctly in `.env` file?

### Frontend won't start?
- Make sure Node.js 18+ is installed: `node --version`
- Try deleting `node_modules` and run `npm install` again
- Check if port 3000 is already in use

### No data showing?
- Check backend is running at http://localhost:8000
- Open browser console (F12) to see any errors
- Verify API keys are valid (test at http://localhost:8000/docs)

### Stock not found?
- Use valid US stock symbols (e.g., AAPL, not Apple)
- Try different symbols if one doesn't work
- Some stocks may not have complete data

## 🎯 What's Next?

**Phase 2 - Portfolio Tracking** (Coming in next iteration):
- Track your holdings
- Calculate P&L
- Performance charts
- Transaction history

**Phase 3 - Advanced Features**:
- Investment thesis tracking
- Automated alerts
- Catalyst detection
- Long-term trend monitoring

## 💡 Tips

- **Rate Limits**: Free APIs have limits. Data is cached to minimize requests.
- **Best Stocks**: Try large-cap tech stocks (AAPL, GOOGL, MSFT) for best data coverage
- **News**: NewsAPI free tier gives 100 requests/day. Use wisely!
- **AI**: Groq is fast and generous with free tier limits

## ❓ Need Help?

Check the main README.md for detailed documentation and project structure.

---

Enjoy your AI-powered finance assistant! 🚀📈
