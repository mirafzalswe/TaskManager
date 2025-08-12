from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import settings 

# Disable echo to avoid noisy SQL logs in non-dev environments
engine = create_engine(settings.DATABASE_URL, echo=False)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db 
    finally:
        db.close()