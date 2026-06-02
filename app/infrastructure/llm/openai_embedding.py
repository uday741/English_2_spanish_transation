from typing import List
from openai import OpenAI
from app.domain.interfaces.embedding import IEmbeddingService
from app.infrastructure.config import settings

class OpenAIEmbeddingService(IEmbeddingService):
    def __init__(self):
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)

    def get_embedding(self, text: str) -> List[float]:
        response = self.client.embeddings.create(
            input=text,
            model="text-embedding-3-small"
        )
        return response.data[0].embedding
