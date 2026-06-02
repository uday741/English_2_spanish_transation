from app.domain.interfaces.translation import TranslationProvider
from app.infrastructure.parsers.html_parser import HTMLParserService
from app.infrastructure.storage.minio_storage import MinIOStorage
from app.infrastructure.repositories.translation_memory_repo import TranslationMemoryRepository
from sqlalchemy.orm import Session
from app.infrastructure.database.models import Document, Translation, TranslationMemory
import logging

logger = logging.getLogger(__name__)

class TranslationService:
    def __init__(self, provider: TranslationProvider, storage: MinIOStorage, db: Session, tm_repo: TranslationMemoryRepository):
        self.provider = provider
        self.storage = storage
        self.db = db
        self.tm_repo = tm_repo
        self.parser = HTMLParserService()

    def translate_document(self, document_id: int):
        doc = self.db.query(Document).get(document_id)
        if not doc:
            raise Exception("Document not found")

        # 1. Fetch from MinIO (Mock fetch)
        logger.info(f"Fetching document {doc.filename}")
        # In a real app, use self.storage.client.get_object
        html_content = "<html><body><h1>Test</h1></body></html>" 

        # 2. Extract segments
        segments = self.parser.extract_segments(html_content)
        
        # 3. Translate segments with Memory Lookup
        translations = {}
        for seg in segments:
            # A. Check Memory
            cached = self.tm_repo.search(seg['text'])
            if cached:
                logger.info(f"Cache hit for: {seg['text']}")
                translated_text = cached.translated_text
            else:
                # B. Call GenAI
                logger.info(f"Cache miss, calling GenAI for: {seg['text']}")
                translated_text = self.provider.translate(seg['text'], doc.target_language)
                
                # C. Save to Memory
                tm_entry = TranslationMemory(
                    source_text=seg['text'],
                    translated_text=translated_text,
                    language_pair=f"en-{doc.target_language}"
                )
                self.tm_repo.add(tm_entry)
            
            translations[seg['id']] = translated_text
            
            # Save translation to DB
            translation_record = Translation(
                document_id=doc.id,
                source_text=seg['text'],
                translated_text=translated_text
            )
            self.db.add(translation_record)
        
        self.db.commit()

        # 4. Reconstruct
        translated_html = self.parser.replace_segments(html_content, translations)
        
        # 5. Store result back
        self.storage.upload(f"translated_{doc.filename}", translated_html.encode('utf-8'))
        
        # 6. Update status
        doc.status = "completed"
        self.db.commit()
        logger.info(f"Translation completed for {doc.filename}")
