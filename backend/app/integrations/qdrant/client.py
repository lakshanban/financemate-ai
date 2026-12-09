from qdrant_client import AsyncQdrantClient

from app.core.config import settings

def create_qdrant_client() -> AsyncQdrantClient:
  client_options = {
    "url": settings.QDRANT_URL,
    "timeout": 10
  }

  if settings.QDRANT_API_KEY:
    client_options["api_key"] = settings.QDRANT_API_KEY

  return AsyncQdrantClient(**client_options)
