import os

# Base directory
BASE_DIR = r"D:\Ayush\financeAgent"
os.chdir(BASE_DIR)

# Create directory structure
dirs = [
    "backend/app/models",
    "backend/app/services",
    "backend/app/routes",
    "backend/app/utils",
    "frontend/src/components",
    "frontend/src/pages",
    "frontend/src/services",
    "frontend/src/hooks",
    "database"
]

print("Creating directories...")
for d in dirs:
    os.makedirs(d, exist_ok=True)
    print(f"✓ {d}")

# Create backend files
files = {
    "backend/requirements.txt": """fastapi==0.109.0
uvicorn[standard]==0.27.0
python-dotenv==1.0.0
sqlalchemy==2.0.25
pydantic==2.5.3
pydantic-settings==2.1.0
yfinance==0.2.36
requests==2.31.0
groq==0.4.2
python-multipart==0.0.6
aiohttp==3.9.3
""",
    "backend/.env.example": """# Groq API Key for AI summaries
GROQ_API_KEY=your_groq_api_key_here

# NewsAPI Key for news data
NEWS_API_KEY=your_newsapi_key_here

# Optional: Finnhub API Key
FINNHUB_API_KEY=your_finnhub_key_here

# Database
DATABASE_URL=sqlite:///./database/pulse.db

# CORS Origins (comma-separated)
CORS_ORIGINS=http://localhost:3000,http://localhost:5173

# Server
HOST=0.0.0.0
PORT=8000
""",
    "backend/.gitignore": """*.pyc
__pycache__/
*.py[cod]
*$py.class
.env
venv/
.venv
ENV/
database/*.db
database/*.db-journal
""",
    "backend/app/__init__.py": "",
    "backend/app/models/__init__.py": "",
    "backend/app/services/__init__.py": "",
    "backend/app/routes/__init__.py": "",
    "backend/app/utils/__init__.py": "",
}

print("\nCreating files...")
for filepath, content in files.items():
    with open(filepath, 'w') as f:
        f.write(content)
    print(f"✓ {filepath}")

print("\n✅ Setup complete!")
