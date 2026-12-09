from qdrant_client import AsyncQdrantClient, models

from app.core.config import settings

async def ensure_financial_documents_collection(
    client: AsyncQdrantClient
) -> None:
  
  collection_name = settings.QDRANT_COLLECTION

  collection_exists = await client.collection_exists(
    collection_name=collection_name
  )

  if collection_exists:
    return

  await client.create_collection(
    collection_name=collection_name,
    vectors_config=models.VectorParams(
      size=settings.QDRANT_VECTOR_SIZE,
      distance=models.Distance.COSINE
    ),
  )

