from google import genai
from app.core.config import settings

def create_gemini_client() -> genai.Client:
  if not settings.GEMINI_API_KEY:
    raise RuntimeError(
      "GEMINI_API_KEY is not configured. Add it to your env file"
    )

  return genai.Client(api_key=settings.GEMINI_API_KEY)

