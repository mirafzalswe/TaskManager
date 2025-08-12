from sqlalchemy import create_engine
from .base import Base
from .models import Task  # This will import all your models
from .session import engine

def init_db():
    # This will create all tables in the database
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")

if __name__ == "__main__":
    init_db()
