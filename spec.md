# AI HTML Translation Platform

## Production Architecture Specification v1.0

### Author

Principal Architect

### Version

1.0

### Status

Approved for Development

---

# Executive Summary

Build a production-grade AI-powered HTML Translation Platform that translates English HTML documents into Spanish while preserving document structure and minimizing LLM costs through Translation Memory.

The platform is designed for approximately 100 active business users and should support future scaling without requiring architectural rewrites.

The system must provide:

* HTML Upload
* HTML Translation
* Translation Memory
* Semantic Similarity Search
* LLM Translation
* Cost Optimization
* Background Processing
* Audit Logging
* Monitoring
* Production Deployment

---

# Business Goals

## Primary Goals

* Translate English HTML into Spanish.
* Preserve original HTML structure.
* Reduce LLM spend through translation memory.
* Allow non-technical users to upload and download documents.
* Learn from historical translations.

## Secondary Goals

* Future multilingual support.
* Future PDF support.
* Future API integrations.
* Enterprise deployment readiness.

---

# User Roles

## Translator

Permissions:

* Upload HTML
* View translation status
* Download translated HTML

## Administrator

Permissions:

* Manage users
* Monitor jobs
* Configure providers
* Manage translation memory

## System

Responsibilities:

* Process jobs
* Store translations
* Update memory
* Monitor health

---

# Functional Requirements

## Upload HTML

Users must be able to:

* Upload HTML files
* Drag and drop files
* Paste HTML content

Maximum file size:

* 50 MB

Supported formats:

* .html
* .htm

---

## HTML Parsing

Extract only translatable content.

Translate:

* Paragraphs
* Headings
* Tables
* Lists
* Labels
* Link text
* Button text

Do NOT translate:

* CSS
* JavaScript
* IDs
* Class names
* URLs
* Data attributes

DOM structure must remain unchanged.

---

## Translation Workflow

Step 1

Upload HTML

Step 2

Parse DOM

Step 3

Extract translatable segments

Step 4

Translation Memory Search

Step 5

Exact Match Lookup

Step 6

Semantic Match Lookup

Step 7

Translate Missing Segments

Step 8

Update Translation Memory

Step 9

Reconstruct HTML

Step 10

Return Translated HTML

---

## Translation Memory

Store:

* Source Text
* Target Text
* Embedding
* Language Pair
* Usage Count
* Confidence Score

Support:

### Exact Match

100% text match

### Fuzzy Match

95% similarity

### Semantic Match

Embedding similarity search

### Fallback

LLM Translation

---

# Non-Functional Requirements

## Availability

99.5%

## Response Time

Small documents:

< 10 seconds

Large documents:

Asynchronous processing

## Scalability

100 active users

10 concurrent translations

100,000 translation memory records

Future scalability to 1 million records.

---

# Technology Stack

## Backend

Python 3.11

FastAPI

Reason:

* Async support
* OpenAPI
* High performance

---

## Frontend

Streamlit

Reason:

* Rapid development
* Internal business users
* Low maintenance

---

## Database

PostgreSQL

Responsibilities:

* Users
* Documents
* Jobs
* Audit Logs

---

## Cache

Redis

Responsibilities:

* Session cache
* Translation cache
* Rate limiting

---

## Vector Database

Qdrant

Responsibilities:

* Embedding storage
* Similarity search
* Translation memory

---

## Background Processing

Dramatiq

Broker:

Redis

Responsibilities:

* Translation jobs
* Embedding generation
* Batch processing

---

## Object Storage

MinIO

Responsibilities:

* HTML storage
* Translation outputs
* Audit archives

---

## ORM

SQLAlchemy

---

## Migration Tool

Alembic

---

## Configuration

Pydantic Settings

Environment Variables

---

## Logging

Structured JSON Logging

Python Logging

---

## Monitoring

Prometheus

Grafana

---

## Error Tracking

Sentry

---

# System Architecture

## Components

Frontend

Streamlit

↓

API Layer

FastAPI

↓

Application Services

Translation Service
Document Service
Memory Service
User Service

↓

Infrastructure Layer

PostgreSQL
Redis
Qdrant
MinIO

↓

External Providers

OpenAI
Gemini

---

# Project Structure

translation-platform/

app/

api/
routers/
middleware/
dependencies/

application/

services/
use_cases/
workflows/

domain/

entities/
repositories/
interfaces/

infrastructure/

database/
cache/
storage/
vector_db/
llm/
parsers/

workers/

tasks/
consumers/

tests/

unit/
integration/
e2e/

scripts/

docker/

docs/

---

# Database Design

## users

id
email
password_hash
role
created_at

## documents

id
user_id
filename
status
source_language
target_language
created_at

## jobs

id
document_id
status
started_at
completed_at

## translations

id
document_id
source_text
translated_text

## translation_memory

id
source_text
translated_text
embedding
language_pair
usage_count

## audit_logs

id
event_type
user_id
payload
created_at

---

# API Design

POST /documents/upload

Upload HTML

POST /translations/start

Start translation

GET /jobs/{id}

Check status

GET /documents/{id}

Get document

GET /documents/{id}/download

Download translated file

GET /health

Health endpoint

---

# Background Job Design

Translation Request

↓

API

↓

Redis Queue

↓

Dramatiq Worker

↓

Translation Service

↓

Translation Memory Search

↓

LLM Translation

↓

Store Results

↓

Notify User

---

# Translation Provider Abstraction

Abstract Interface

TranslationProvider

Methods:

translate()

estimate_cost()

count_tokens()

Implementations:

OpenAIProvider

GeminiProvider

Provider selected through configuration.

---

# Security

JWT Authentication

Password Hashing

Argon2

Input Validation

Pydantic

Secrets Management

Environment Variables

Rate Limiting

Redis

HTTPS Required

Production Only

---

# Observability

Metrics

* Translation Count
* Cache Hit Rate
* Average Translation Time
* LLM Cost
* Error Rate

Logs

* Request Logs
* Audit Logs
* Worker Logs

Tracing Ready

OpenTelemetry

---

# Deployment

Docker Compose

Services:

* FastAPI
* Streamlit
* PostgreSQL
* Redis
* Qdrant
* MinIO
* Worker

---

# CI/CD

GitHub Actions

Pipeline:

Lint

↓

Unit Tests

↓

Integration Tests

↓

Build Docker Images

↓

Security Scan

↓

Deploy

---

# Testing Strategy

Unit Tests

Target Coverage:

80%

Integration Tests

* API
* Database
* Redis
* Qdrant

End-to-End Tests

* Upload
* Translate
* Download

Performance Tests

* 100 Concurrent Users
* 10 Concurrent Translation Jobs

---

# Future Roadmap

Phase 2

* Multi-language support
* Translation review workflow

Phase 3

* PDF support
* DOCX support

Phase 4

* Customer-facing UI
* SSO
* Enterprise integrations

Phase 5

* Kubernetes deployment
* Horizontal scaling
* Multi-region deployment

---

# Success Criteria

* HTML structure preserved
* Translation memory hit rate > 60%
* Translation accuracy acceptable for business users
* Average cost reduction > 50%t


* Support 100 active users
* Production deployment completed
