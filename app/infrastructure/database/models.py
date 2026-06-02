from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, JSON
from sqlalchemy.sql import func
from app.infrastructure.database.base import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, index=True)
    password_hash = Column(String)
    role = Column(String)
    created_at = Column(DateTime, default=func.now())

class Document(Base):
    __tablename__ = "documents"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    filename = Column(String)
    status = Column(String)
    source_language = Column(String)
    target_language = Column(String)
    created_at = Column(DateTime, default=func.now())

class Job(Base):
    __tablename__ = "jobs"
    id = Column(Integer, primary_key=True)
    document_id = Column(Integer, ForeignKey("documents.id"))
    status = Column(String)
    started_at = Column(DateTime)
    completed_at = Column(DateTime)

class Translation(Base):
    __tablename__ = "translations"
    id = Column(Integer, primary_key=True)
    document_id = Column(Integer, ForeignKey("documents.id"))
    source_text = Column(Text)
    translated_text = Column(Text)

class TranslationMemory(Base):
    __tablename__ = "translation_memory"
    id = Column(Integer, primary_key=True)
    source_text = Column(Text)
    translated_text = Column(Text)
    embedding = Column(Text)  # To be handled as JSON/vector in production
    language_pair = Column(String)
    usage_count = Column(Integer, default=0)

class AuditLog(Base):
    __tablename__ = "audit_logs"
    id = Column(Integer, primary_key=True)
    event_type = Column(String)
    user_id = Column(Integer, ForeignKey("users.id"))
    payload = Column(JSON)
    created_at = Column(DateTime, default=func.now())
