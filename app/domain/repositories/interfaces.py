from abc import ABC, abstractmethod
from typing import List, Optional
from app.infrastructure.database.models import User, Document, Job, Translation, TranslationMemory, AuditLog

class IRepository(ABC):
    pass

class IUserRepository(IRepository):
    @abstractmethod
    def get_by_id(self, user_id: int) -> Optional[User]:
        pass

class IDocumentRepository(IRepository):
    @abstractmethod
    def get_by_id(self, document_id: int) -> Optional[Document]:
        pass
    
    @abstractmethod
    def add(self, document: Document) -> None:
        pass

class ITranslationMemoryRepository(IRepository):
    @abstractmethod
    def search(self, source_text: str) -> Optional[TranslationMemory]:
        pass
    
    @abstractmethod
    def add(self, entry: TranslationMemory) -> None:
        pass
