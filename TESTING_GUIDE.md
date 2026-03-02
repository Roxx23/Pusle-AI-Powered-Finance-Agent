# ✅ Testing Checklist - Pulse Finance Assistant

## Quick Health Check (2 minutes)

### 1. Backend Health
Open your browser and visit these URLs:

**Test 1: API Root**
```
http://localhost:8000
```
✅ Expected: JSON response with API information
```json
{
  "name": "Pulse Finance API",
  "version": "1.0.0",
  "status": "running",
  ...
}
```

**Test 2: Health Check**
```
http://localhost:8000/health
```
✅ Expected: `{"status": "healthy"}`

**Test 3: API Documentation**
```
http://localhost:8000/docs
```
✅ Expected: Swagger UI page with all endpoints listed

**Test 4: Stock Data**
```
http://localhost:8000/stocks/AAPL
```
✅ Expected: JSON with stock data (price, change, etc.)

**Test 5: News**
```
http://localhost:8000/news?query=AAPL&limit=5
```
✅ Expected: JSON with news articles

**Test 6: AI Summary**
```
http://localhost:8000/ai/summarize-news?symbol=AAPL&limit=5
```
✅ Expected: JSON with AI summary, sentiment, key points

---

### 2. Frontend Health
Open your browser:

**Test 1: Home Page**
```
http://localhost:3000
```
✅ Expected: 
- See "Pulse" title
- Search bar visible
- Popular stocks buttons (AAPL, TSLA, etc.)
- 4 feature cards (Real-Time Data, Curated News, AI Summaries, Risk Analysis)

**Test 2: Search Functionality**
1. Click search bar
2. Type "AAPL"
3. Press Enter

✅ Expected: Navigate to stock page

**Test 3: Stock Page**
After searching, you should see:
- ✅ Stock symbol and name at top
- ✅ Current price with green/red change indicator
- ✅ Market data (Market Cap, P/E Ratio, Volume, Div Yield)
- ✅ About section (company description)
- ✅ AI Summary card with sentiment badge
- ✅ Key points listed
- ✅ Risks and opportunities boxes
- ✅ News articles with images and dates
- ✅ "Back to Home" button works

---

## Detailed Feature Testing (5 minutes)

### 3. Test Multiple Stocks

Try each of these symbols:

**Tech Stocks:**
- [ ] AAPL (Apple)
- [ ] MSFT (Microsoft)
- [ ] GOOGL (Google)
- [ ] META (Meta/Facebook)
- [ ] NVDA (NVIDIA)

**Consumer:**
- [ ] TSLA (Tesla)
- [ ] AMZN (Amazon)
- [ ] NFLX (Netflix)
- [ ] DIS (Disney)

**Other:**
- [ ] AMD (AMD)

For each stock, verify:
✅ Price displays
✅ Change % shows (green for positive, red for negative)
✅ Company name shows
✅ About section has text
✅ News articles load
✅ AI summary generates

---

### 4. Test UI Components

**Navigation:**
- [ ] Click "Back to Home" → returns to homepage
- [ ] Search from stock page → loads new stock
- [ ] Browser back button works

**Loading States:**
- [ ] See spinner while data loads
- [ ] No broken images
- [ ] Smooth transitions

**Error Handling:**
- [ ] Search for invalid symbol (e.g., "ZZZZZ")
- [ ] Should see error message
- [ ] Error message is readable

**Responsiveness:**
- [ ] Resize browser window
- [ ] Layout adapts to smaller screens
- [ ] All content remains accessible

---

### 5. Test AI Features

**AI Summary Card:**
- [ ] Summary text is readable and relevant
- [ ] Sentiment badge shows (Bullish/Bearish/Neutral)
- [ ] Badge color matches sentiment (green/red/yellow)
- [ ] Key points listed (3-5 bullet points)
- [ ] Opportunities box shows (if any)
- [ ] Risks box shows (if any)

**Quality Check:**
- [ ] Summary makes sense
- [ ] Not generic/template text
- [ ] Relates to the specific stock

---

### 6. Test News Integration

**News Articles:**
- [ ] Multiple articles show (up to 20)
- [ ] Article titles are clickable
- [ ] Images load (some may be missing - that's OK)
- [ ] Source name shows (e.g., "Reuters", "Bloomberg")
- [ ] Date shows
- [ ] Clicking article opens in new tab

**Content Quality:**
- [ ] Articles are recent (within last few days/weeks)
- [ ] Articles relate to the searched stock
- [ ] Mix of different sources

---

### 7. Backend Console Check

Look at your backend terminal (where uvicorn is running):

**Good Signs:**
```
INFO:     127.0.0.1:xxxxx - "GET /stocks/AAPL HTTP/1.1" 200 OK
INFO:     127.0.0.1:xxxxx - "GET /news?query=AAPL&limit=20 HTTP/1.1" 200 OK
INFO:     127.0.0.1:xxxxx - "GET /ai/summarize-news?symbol=AAPL HTTP/1.1" 200 OK
```

**Expected Messages:**
- [ ] `200 OK` status codes (mostly)
- [ ] May see "using mock data fallback" (OK if Yahoo is rate limited)
- [ ] May see "All methods failed" (OK, falling back to demo data)

**Warning Signs (but non-critical):**
- `429 Too Many Requests` - Yahoo Finance rate limit (app uses fallback)
- `Error fetching stock data` - Using demo data instead
- Pandas warnings - Ignore these

**Bad Signs (need fixing):**
- `500 Internal Server Error` - Backend crash
- `ModuleNotFoundError` - Missing dependencies
- `Connection refused` - Backend not running

---

### 8. Frontend Console Check

Open browser developer tools (F12):

**Console Tab:**
- [ ] No red errors
- [ ] May see warnings (yellow) - OK
- [ ] Network requests succeed

**Network Tab:**
- [ ] Requests to `/stocks/`, `/news`, `/ai/` show status 200
- [ ] Response times reasonable (< 5 seconds)
- [ ] No failed requests (red)

---

## Performance Testing

### 9. Speed Test

**Stock Search:**
- [ ] Search → Results in < 3 seconds (with cache)
- [ ] Second search of same stock → Instant (cached)

**News Loading:**
- [ ] News appears in < 5 seconds
- [ ] Images load progressively

**AI Summary:**
- [ ] Summary generates in < 10 seconds
- [ ] May be slower first time (no cache)

---

## API Keys Verification

### 10. Check Your API Keys Work

**In backend terminal, look for:**

**Groq (AI):**
```
✅ Good: AI summary generates successfully
❌ Bad: "Error generating AI summary: Error code: 401"
```
If bad: Check `GROQ_API_KEY` in `.env`

**NewsAPI:**
```
✅ Good: News articles appear
❌ Bad: "Error fetching from NewsAPI"
```
If bad: Check `NEWS_API_KEY` in `.env`

**Yahoo Finance:**
```
✅ Good: Real stock data (not demo)
⚠️ OK: Using demo data (rate limited)
```
This will work automatically after 10-15 minutes

---

## Common Issues & Solutions

### Issue: "Stock not found" or 404 error
**Solution:** Yahoo is rate limited, using demo data. Try:
- Wait 10 minutes
- Use demo stocks: AAPL, TSLA, GOOGL, MSFT, META, AMZN, NVDA
- Get Finnhub API key (free at finnhub.io)

### Issue: No news showing
**Solution:** 
- Check NewsAPI key in `.env`
- Free tier: 100 requests/day
- Try different stock symbol

### Issue: AI summary says "Error" or generic text
**Solution:**
- Check Groq API key in `.env`
- Make sure you restarted backend after adding key
- Check backend console for errors

### Issue: Frontend shows nothing
**Solution:**
- Check backend is running (localhost:8000)
- Check browser console (F12) for errors
- Verify CORS in backend (should allow localhost:3000)

### Issue: Blank page
**Solution:**
- Check frontend is running (npm run dev)
- Check for JavaScript errors in console
- Try clearing browser cache

---

## Success Criteria Summary

Your app is working properly if:

✅ **Backend:**
- API responds at localhost:8000
- Can get stock data (real or demo)
- News API returns articles
- AI generates summaries
- No 500 errors

✅ **Frontend:**
- Homepage loads with search bar
- Stock search works
- Stock page shows all sections
- Navigation works
- No console errors

✅ **Data Quality:**
- Stock prices look reasonable
- News articles are relevant
- AI summaries make sense
- Sentiment matches content

✅ **User Experience:**
- Fast loading (< 5 seconds)
- Smooth navigation
- Error messages are helpful
- Mobile responsive

---

## Advanced Testing (Optional)

### Database Testing
```bash
# Check if database was created
ls database/
# Should see: pulse.db
```

### Cache Testing
1. Search for AAPL (first time - slow)
2. Search for AAPL again (should be instant - cached)

### API Documentation Testing
1. Go to http://localhost:8000/docs
2. Try "GET /stocks/{symbol}" endpoint
3. Enter "AAPL" and click "Execute"
4. Should see JSON response

---

## Report Card

Count your ✅ checkmarks:

- **30+/40**: Excellent! Everything working
- **20-29/40**: Good! Minor issues only
- **10-19/40**: Fair - Some features broken
- **<10/40**: Needs troubleshooting

---

## Quick Command Reference

**Start Backend:**
```bash
cd backend
venv\Scripts\activate
uvicorn app.main:app --reload
```

**Start Frontend:**
```bash
cd frontend
npm run dev
```

**Test URLs:**
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Frontend: http://localhost:3000

**Stop Services:**
- Press `Ctrl+C` in each terminal

---

## Need Help?

If multiple things aren't working:
1. Check both terminals are running
2. Verify API keys in `.env`
3. Restart both backend and frontend
4. Check INSTALL_TROUBLESHOOTING.md
5. Review error messages in backend console

**Most Common Fix:**
```bash
# Backend
cd backend
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload

# Frontend (new terminal)
cd frontend
npm install
npm run dev
```
