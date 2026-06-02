import dramatiq
from dramatiq.middleware import Retries
import logging

logger = logging.getLogger(__name__)

# Middleware for retries (exponential backoff is default)
dramatiq.get_broker().add_middleware(Retries())

@dramatiq.actor(max_retries=3)
def translate_document_task(document_id: int):
    logger.info(f"Starting translation for document {document_id}")
    # Business logic to be injected later:
    # 1. Fetch document
    # 2. Extract HTML segments
    # 3. Translate segments (using TranslationService)
    # 4. Reconstruct HTML
    # 5. Store result in MinIO and DB
    # 6. Notify user
    logger.info(f"Completed translation for document {document_id}")

@dramatiq.actor
def failure_handler(message, exception):
    logger.error(f"Task failed: {message.message_id}. Error: {exception}")
