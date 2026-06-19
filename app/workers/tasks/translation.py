import dramatiq
import logging
from app.infrastructure.database.session import SessionLocal
from app.infrastructure.storage.minio_storage import MinIOStorage
from app.infrastructure.llm.openai_provider import OpenAIProvider
from app.infrastructure.vector_db.qdrant_client import QdrantVectorDB
from app.infrastructure.llm.openai_embedding import OpenAIEmbeddingService
from app.infrastructure.repositories.translation_memory_repo import TranslationMemoryRepository
from app.application.services.translation_service import TranslationService

logger = logging.getLogger(__name__)

@dramatiq.actor(max_retries=3)
def translate_document_task(document_id: int):
    logger.info(f"Starting translation for document {document_id}")
    
    db = SessionLocal()
    try:
        # Initialize dependencies
        provider = OpenAIProvider()
        storage = MinIOStorage()
        
        # New dependencies for TM
        vector_db = QdrantVectorDB()
        embedding_service = OpenAIEmbeddingService()
        tm_repo = TranslationMemoryRepository(db, vector_db, embedding_service)
        
        # Initialize service with TM repository
        service = TranslationService(provider, storage, db, tm_repo)
        
        # Execute service
        service.translate_document(document_id)
        logger.info(f"Completed translation for document {document_id}")
    except Exception as e:
        logger.error(f"Task failed for document {document_id}: {e}")
        raise e
    finally:
        db.close()

@dramatiq.actor
def failure_handler(message, exception):
    logger.error(f"Task failed: {message.message_id}. Error: {exception}")
