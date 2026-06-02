import json
from typing import Optional
from sqlalchemy.orm import Session
from app.domain.repositories.interfaces import ITranslationMemoryRepository
from app.infrastructure.database.models import TranslationMemory
from app.infrastructure.vector_db.qdrant_client import QdrantVectorDB
from app.domain.interfaces.embedding import IEmbeddingService

class TranslationMemoryRepository(ITranslationMemoryRepository):
    def __init__(self, db: Session, vector_db: QdrantVectorDB, embedding_service: IEmbeddingService):
        self.db = db
        self.vector_db = vector_db
        self.embedding_service = embedding_service

    def add(self, entry: TranslationMemory) -> None:
        # Generate embedding
        vector = self.embedding_service.get_embedding(entry.source_text)
        entry.embedding = json.dumps(vector)
        
        # Save to DB
        self.db.add(entry)
        self.db.commit()
        self.db.refresh(entry)
        
        # Save to Vector DB
        self.vector_db.upsert(id=entry.id, vector=vector, payload={"source_text": entry.source_text})

    def search(self, source_text: str) -> Optional[TranslationMemory]:
        # Generate embedding for search
        vector = self.embedding_service.get_embedding(source_text)
        
        # Search in Vector DB
        results = self.vector_db.search(vector=vector, limit=1)
        
        if results and results[0].score > 0.9: # Semantic threshold
            tm_id = results[0].id
            return self.db.query(TranslationMemory).filter(TranslationMemory.id == tm_id).first()
            
        return None
