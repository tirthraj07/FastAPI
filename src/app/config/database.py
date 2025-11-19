from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from src.app.config.app_config import app_config

from sqlalchemy.orm import Session
from typing import Generator

engine = create_engine(
    app_config["database_url"],
    pool_size=10,            # number of DB connections
    max_overflow=20,         # extra connections allowed
    pool_timeout=30,
    pool_recycle=1800,       # prevent stale connections
)

SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine
)

Base = declarative_base()

# Dependency injected into routes
def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()