from fastapi import FastAPI
from app.api.routers import health, documents

app = FastAPI(title="AI HTML Translation Platform")

app.include_router(health.router, prefix="/api/v1")
app.include_router(documents.router, prefix="/api/v1")
