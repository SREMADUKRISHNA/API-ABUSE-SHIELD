import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# VSMK API Abuse Shield Database Setup
DATABASE_URL = "sqlite:///./api_abuse_shield.db"

engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    # Ensure all models are imported before calling this
    from storage import models
    Base.metadata.create_all(bind=engine)
