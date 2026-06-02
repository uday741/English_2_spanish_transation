from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance
from app.infrastructure.config import settings
from typing import List

class QdrantVectorDB:
    def __init__(self):
        self.client = QdrantClient(url=settings.QDRANT_URL)
        self.collection_name = "translation_memory"
        self._ensure_collection()

    def _ensure_collection(self):
        if not self.client.collection_exists(self.collection_name):
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(size=1536, distance=Distance.COSINE),
            )

    def upsert(self, id: int, vector: List[float], payload: dict):
        self.client.upsert(
            collection_name=self.collection_name,
            points=[{"id": id, "vector": vector, "payload": payload}]
        )

    def search(self, vector: List[float], limit: int = 1):
        return self.client.search(
            collection_name=self.collection_name,
            query_vector=vector,
            limit=limit,
        )
