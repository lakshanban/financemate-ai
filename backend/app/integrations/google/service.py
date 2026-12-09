from google import genai
from google.genai import types

from app.core.config import settings

class GeminiService:
  def __init__(self, client: genai.Client):
    self.client = client.aio

  async def generate_text(self, prompt: str) -> str:
    if not prompt.strip():
      raise ValueError("Prompt cannot be empty")

    response = await self.client.models.generate_content(
      model=settings.GEMINI_MODEL,
      contents=prompt,
    )

    if not response.text:
      raise RuntimeError("Gemini returned an empty response.")

    return response.text

  async def embed_text(self, text: str) -> list[float]:
        if not text.strip():
            raise ValueError("Text to embed cannot be empty.")

        response = await self.client.models.embed_content(
            model=settings.GEMINI_EMBEDDING_MODEL,
            contents=text,
            config=types.EmbedContentConfig(
                output_dimensionality=settings.QDRANT_VECTOR_SIZE,
            ),
        )

        if not response.embeddings:
            raise RuntimeError("Gemini returned no embeddings.")

        embedding = response.embeddings[0].values

        if embedding is None:
            raise RuntimeError("Gemini returned an empty embedding.")

        if len(embedding) != settings.QDRANT_VECTOR_SIZE:
            raise RuntimeError(
                f"Expected {settings.QDRANT_VECTOR_SIZE} dimensions, "
                f"received {len(embedding)}."
            )

        return list(embedding)