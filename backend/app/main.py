from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.v1.router import api_router
from app.core.config import settings
from app.integrations.mongodb.client import create_mongodb_client

@asynccontextmanager
async def lifespan(app: FastAPI):
    mongodb_client = create_mongodb_client()

    app.state.mongodb_client = mongodb_client
    app.state.mongodb_database = mongodb_client[
        settings.MONGODB_DATABASE
    ]

    yield

    await mongodb_client.close()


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
