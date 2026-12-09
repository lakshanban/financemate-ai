from pymongo import AsyncMongoClient

from app.core.config import settings

def create_mongodb_client():
  return AsyncMongoClient(
    settings.MONGODB_URI,
    serverSelectionTimeoutMS=5000,
    connectTimeoutMS=5000,
  )