from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os
import re

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "myapp")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "postgres")

# An empty DATABASE_URL= line in .env counts as unset
DATABASE_URL = os.getenv("DATABASE_URL") or (
    f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# Use the psycopg2 driver from requirements.txt. SQLAlchemy 2.1 otherwise picks
# psycopg (v3) for postgresql:// URLs, and rejects the postgres:// scheme.
DATABASE_URL = re.sub(r"^postgres(ql)?://", "postgresql+psycopg2://", DATABASE_URL)

engine = create_engine(
    DATABASE_URL,
    # Give up after 3s instead of hanging when the database is unreachable
    connect_args={"connect_timeout": 3},
    # Replace connections that went stale (e.g. after a database restart)
    pool_pre_ping=True,
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
