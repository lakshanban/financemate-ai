from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.v1.router import api_router
from app.core.config import settings
from app.integrations.mongodb.client import create_mongodb_client
from app.integrations.qdrant.client import create_qdrant_client
from app.integrations.qdrant.collections import (
   ensure_financial_documents_collection
)

from app.integrations.google.client import create_gemini_client
from app.integrations.google.service import GeminiService

@asynccontextmanager
async def lifespan(app: FastAPI):
    mongodb_client = create_mongodb_client()
    qdrant_client = create_qdrant_client()

    app.state.mongodb_client = mongodb_client
    app.state.mongodb_database = mongodb_client[
        settings.MONGODB_DATABASE
    ]

    app.state.qdrant_client = qdrant_client

    try:
       await ensure_financial_documents_collection(qdrant_client)

       if settings.GEMINI_API_KEY:
            gemini_client = create_gemini_client()
            app.state.gemini_client = gemini_client.aio
            app.state.gemini_service = GeminiService(gemini_client)
       else:
            app.state.gemini_client = None
            app.state.gemini_service = None
       
       yield

    finally:
       if gemini_client is not None:
        await gemini_client.aio.aclose()
       await mongodb_client.close()
       await qdrant_client.close()


app = FastAPI(
    title=settings.APP_NAME,
    description="Personal Financial Intelligence Platform powered by AI",
    version="0.1.0",
    debug=settings.DEBUG,
    lifespan=lifespan
)


app.include_router(
    api_router,
    prefix=settings.API_V1_PREFIX,
)


@app.get("/", tags=["Root"])
async def root():
  return {
      "application": settings.APP_NAME,
      "environment": settings.APP_ENV,
      "version": "0.1.0",
      "message": "Welcome to FinanceMate AI",
      "docs": "/docs",
  }
