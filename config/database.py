from motor.motor_asyncio import AsyncIOMotorClient
import os

MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017/myapp")

# Fail fast (3s instead of the 30s default) when MongoDB is unreachable, so
# requests don't hang. The client reconnects on its own when MongoDB is back.
client = AsyncIOMotorClient(MONGODB_URI, serverSelectionTimeoutMS=3000)
db = client.get_default_database()

def get_db():
    return db
