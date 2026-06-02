from fastapi import APIRouter, Depends, UploadFile, File
from app.api.dependencies.auth import get_current_user
from app.infrastructure.database.session import get_db
from app.infrastructure.database.models import Document
from app.infrastructure.storage.minio_storage import MinIOStorage
from app.workers.tasks.translation import translate_document_task
from sqlalchemy.orm import Session

router = APIRouter()
storage = MinIOStorage()

@router.post("/documents/upload")
async def upload_document(
    file: UploadFile = File(...),
    current_user: str = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # 1. Save to MinIO
    content = await file.read()
    storage.upload(file.filename, content)
    
    # 2. Save to DB
    doc = Document(
        filename=file.filename,
        status="uploaded",
        source_language="en",
        target_language="es"
        # user_id would be mapped here
    )
    db.add(doc)
    db.commit()
    db.refresh(doc)
    
    # 3. Trigger background task
    translate_document_task.send(doc.id)
    
    return {"id": doc.id, "filename": file.filename, "status": "uploaded"}
