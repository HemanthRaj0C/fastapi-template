from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from dotenv import load_dotenv
import os

# Load .env before importing config, so the database settings are read from it
load_dotenv()

from config.database import SessionLocal  # noqa: E402

app = FastAPI(title="FastAPI Backend with PostgreSQL")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# A plain "def" (not "async def"): SQLAlchemy calls here are blocking, and
# FastAPI runs sync endpoints in a worker thread, so a slow database can't
# freeze the whole server.
@app.get("/api/health")
def health_check():
    database = False
    try:
        with SessionLocal() as db:
            db.execute(text("SELECT 1"))
        database = True
    except Exception:
        pass
    return {
        "status": "ok",
        "message": "Backend is running!",
        "database": database
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 5000))
    uvicorn.run(app, host="0.0.0.0", port=port)
