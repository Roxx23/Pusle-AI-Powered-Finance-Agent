import sys
sys.path.append("D:\\Ayush\\financeAgent\\backend")

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.services.risk_detection_service import RiskDetectionService

# Create test database session
engine = create_engine("sqlite:///D:\\Ayush\\financeAgent\\database\\pulse.db")
SessionLocal = sessionmaker(bind=engine)
db = SessionLocal()

try:
    print("Testing RiskDetectionService...")
    service = RiskDetectionService(db)
    print("Service created successfully")
    
    print("Analyzing risks for AAPL...")
    risks = service.analyze_risks(portfolio_id=4, symbol="AAPL")
    print(f"Found {len(risks)} risks")
    
    for risk in risks:
        print(f"  [{risk.severity}] {risk.category}: {risk.description[:80]}")
    
except Exception as e:
    print(f"ERROR: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
finally:
    db.close()
