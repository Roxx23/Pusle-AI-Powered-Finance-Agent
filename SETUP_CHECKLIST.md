# ✅ Setup Checklist - Pulse Finance Assistant

Follow this checklist to get your app running:

## ☑️ Pre-Setup
- [ ] Python 3.9+ installed (`python --version`)
- [ ] Node.js 18+ installed (`node --version`)
- [ ] Internet connection for API calls

## ☑️ Get API Keys

### Groq API (Required)
- [ ] Sign up at https://console.groq.com
- [ ] Create API key
- [ ] Copy key somewhere safe

### NewsAPI (Required)
- [ ] Sign up at https://newsapi.org  
- [ ] Get free API key (100 requests/day)
- [ ] Copy key somewhere safe

### Finnhub (Optional)
- [ ] Sign up at https://finnhub.io
- [ ] Get API key
- [ ] Copy key somewhere safe

## ☑️ Backend Setup

```bash
cd backend
```

- [ ] Create virtual environment: `python -m venv venv`
- [ ] Activate venv: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Mac/Linux)
- [ ] Install dependencies: `pip install -r requirements.txt`
- [ ] Copy environment file: `copy .env.example .env` (Windows) or `cp .env.example .env` (Mac/Linux)
- [ ] Edit `.env` and add your API keys:
  ```
  GROQ_API_KEY=your_groq_key_here
  NEWS_API_KEY=your_newsapi_key_here
  FINNHUB_API_KEY=your_finnhub_key_here (optional)
  ```
- [ ] Save `.env` file

## ☑️ Frontend Setup

Open a NEW terminal (keep backend terminal open):

```bash
cd frontend
```

- [ ] Install dependencies: `npm install`
- [ ] Copy environment file: `copy .env.example .env` (Windows) or `cp .env.example .env` (Mac/Linux)
- [ ] Verify `.env` has: `VITE_API_URL=http://localhost:8000`

## ☑️ Run the Application

### Terminal 1 - Backend
```bash
cd backend
venv\Scripts\activate
uvicorn app.main:app --reload
```

- [ ] Backend starts without errors
- [ ] You see: "Application startup complete"
- [ ] Available at http://localhost:8000
- [ ] Test: Open http://localhost:8000 in browser - should see JSON response

### Terminal 2 - Frontend  
```bash
cd frontend
npm run dev
```

- [ ] Frontend starts without errors
- [ ] You see: "Local: http://localhost:3000/"
- [ ] Available at http://localhost:3000

## ☑️ Test the Application

- [ ] Open browser to http://localhost:3000
- [ ] See "Pulse" homepage with search bar
- [ ] Try searching for "AAPL"
- [ ] See stock price and data
- [ ] See news articles
- [ ] See AI summary card with sentiment
- [ ] Try other stocks: TSLA, GOOGL, MSFT

## ☑️ Verify Features

- [ ] **Stock Data**: Shows price, change %, market cap
- [ ] **Company Info**: Shows sector, industry, about section
- [ ] **News**: Multiple articles with images and dates
- [ ] **AI Summary**: Plain English summary appears
- [ ] **Sentiment**: Shows bullish/bearish/neutral badge
- [ ] **Key Points**: Shows 3-5 bullet points
- [ ] **Risks/Opportunities**: Shows in colored boxes
- [ ] **Navigation**: Back button works, search works
- [ ] **Loading States**: Spinner shows while loading
- [ ] **Error Handling**: Invalid symbol shows error message

## 🐛 Troubleshooting

### Backend Issues

**"Module not found" error**
- [ ] Virtual environment activated? (should see `(venv)` in terminal)
- [ ] Dependencies installed? Run `pip install -r requirements.txt` again

**"Connection refused" or API errors**
- [ ] Check API keys in `.env` are correct
- [ ] Verify API keys are valid (test at provider's website)
- [ ] Check internet connection

**Port already in use**
- [ ] Change port: `uvicorn app.main:app --reload --port 8001`
- [ ] Update frontend `.env`: `VITE_API_URL=http://localhost:8001`

### Frontend Issues

**"Module not found" error**
- [ ] Dependencies installed? Run `npm install` again
- [ ] Try deleting `node_modules` folder and run `npm install`

**Blank page or errors**
- [ ] Check browser console (F12) for errors
- [ ] Verify backend is running at http://localhost:8000
- [ ] Check `.env` file has correct API URL

**No data showing**
- [ ] Backend running and responding?
- [ ] Test backend directly: http://localhost:8000/docs
- [ ] Check browser network tab (F12 → Network) for failed requests

### Data Issues

**"Stock not found"**
- [ ] Use valid US stock symbols (AAPL, not Apple)
- [ ] Try major stocks first: AAPL, GOOGL, MSFT
- [ ] Symbol may not be available in Yahoo Finance

**News not showing**
- [ ] NewsAPI key valid? (100 requests/day limit on free tier)
- [ ] Check backend logs for API errors
- [ ] Try different stock symbol

**AI summary not showing**
- [ ] Groq API key valid?
- [ ] Check backend logs for Groq errors
- [ ] Groq may have rate limits (very generous though)

## 🎉 Success Criteria

You're all set when:
- [x] Backend running at http://localhost:8000
- [x] Frontend running at http://localhost:3000
- [x] Can search and view stock data
- [x] News articles load
- [x] AI summaries generate
- [x] No errors in browser console

## 📚 Next Steps

- [ ] Read `README.md` for full documentation
- [ ] Explore API docs at http://localhost:8000/docs
- [ ] Try different stocks and features
- [ ] Consider deploying to production (see README)

## 🚀 Optional Enhancements

- [ ] Add your own stock watchlist
- [ ] Customize the UI colors
- [ ] Add more data sources
- [ ] Implement portfolio tracking (Phase 2)

---

**Need help?** Check `QUICKSTART.md` or `PROJECT_SUMMARY.md` for more details!
