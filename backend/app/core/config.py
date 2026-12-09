from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
  APP_NAME: str = "FinanceMate AI"
  APP_ENV: str = "development"
  DEBUG: bool = True
  API_V1_PREFIX: str = "/api/v1"

  # Google Gemini
  GEMINI_API_KEY: str = ""
  GEMINI_MODEL: str = "gemini-2.5-flash"
  GEMINI_EMBEDDING_MODEL: str = "gemini-embedding-001"

  # MongoDB
  MONGODB_URI: str = "mongodb://localhost:27017"
  MONGODB_DATABASE: str = "financemate"

    # Qdrant
  QDRANT_URL: str = "http://localhost:6333"
  QDRANT_API_KEY: str | None = None
  QDRANT_COLLECTION: str = "financial_documents"
  QDRANT_VECTOR_SIZE: int = 3072

  # File storage
  STORAGE_DIR: str = "storage"

  model_config = SettingsConfigDict(
    env_file=".env",
    env_file_encoding="utf-8",
    case_sensitive=True,
    extra="ignore"
  )

@lru_cache
def get_settings() -> Settings:
  return Settings()

settings = get_settings()

