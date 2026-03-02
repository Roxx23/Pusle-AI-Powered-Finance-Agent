# 🔧 Installation Troubleshooting Guide

## Issue: Rust/Cargo Required Error

If you see errors about Rust, Cargo, or compiling extensions during `pip install`, follow these solutions:

### Solution 1: Install with Updated Requirements (Recommended)

```bash
cd backend
venv\Scripts\activate
pip install -r requirements.txt
```

I've updated the requirements.txt to use newer versions with pre-built wheels.

### Solution 2: Install Minimal Version First

If still having issues, try the minimal requirements first:

```bash
cd backend
venv\Scripts\activate
pip install -r requirements-minimal.txt
```

Then install Groq separately:
```bash
pip install groq
```

If Groq fails, the app will still work with fallback AI summaries.

### Solution 3: Install Rust (If You Want Full Features)

If you want to use packages that require compilation:

**Option A - Using winget (Windows 10/11):**
```bash
winget install rustlang.rustup
```

**Option B - Manual Install:**
1. Download from: https://rustup.rs/
2. Run the installer
3. Restart your terminal
4. Try `pip install -r requirements.txt` again

### Solution 4: Use Alternative AI Library

If Groq keeps failing, you can use OpenAI's library instead:

1. Edit `backend/requirements.txt`, replace:
   ```
   groq==0.9.0
   ```
   with:
   ```
   openai==1.10.0
   ```

2. Update `backend/app/services/ai_service.py`:
   ```python
   from openai import OpenAI
   
   class AIService:
       def __init__(self):
           # Use Groq via OpenAI-compatible endpoint
           self.client = OpenAI(
               api_key=settings.groq_api_key,
               base_url="https://api.groq.com/openai/v1"
           ) if settings.groq_api_key else None
   ```

## Other Common Issues

### "Module not found" after install
```bash
# Make sure venv is activated
venv\Scripts\activate

# Reinstall
pip install --no-cache-dir -r requirements.txt
```

### Python version issues
```bash
# Check Python version (need 3.9+)
python --version

# If too old, install Python 3.11 from python.org
```

### Permission errors
```bash
# Run as administrator or use --user flag
pip install --user -r requirements.txt
```

### SSL/Certificate errors
```bash
# Temporarily disable SSL verification (not recommended)
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt
```

## Verify Installation

Once installed successfully, test:

```bash
cd backend
venv\Scripts\activate
python -c "import fastapi, yfinance, requests; print('✓ Core packages OK')"
```

Try to import Groq (optional):
```bash
python -c "from groq import Groq; print('✓ Groq available')" 
```

If Groq fails but core packages work, you can still run the app with fallback AI.

## Quick Test Backend

```bash
cd backend
venv\Scripts\activate
python -m app.main
```

Should see: "Application startup complete"

## Still Having Issues?

1. **Start Fresh:**
   ```bash
   # Delete venv and start over
   rmdir /s venv
   python -m venv venv
   venv\Scripts\activate
   pip install --upgrade pip
   pip install -r requirements-minimal.txt
   pip install groq  # Try separately
   ```

2. **Check Python:**
   - Ensure Python 3.9+ (3.11 recommended)
   - Download from https://python.org if needed

3. **Try Without AI:**
   - Comment out groq in requirements.txt
   - App will work without AI summaries
   - You'll still get stock data and news

4. **Use Docker (Advanced):**
   - Create Dockerfile with all dependencies pre-built
   - No local compilation needed

## The App Will Still Work!

Even if Groq fails to install:
- ✅ Stock data works (yfinance)
- ✅ News works (NewsAPI)
- ✅ UI works completely
- ⚠️ AI summaries will use simple fallback (not AI-powered)

The fallback will show:
- List of news article titles
- Simple "neutral" sentiment
- No advanced risk/opportunity analysis

This is fine for testing! You can add AI later.
