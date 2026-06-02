from fastapi import APIRouter, Depends, UploadFile, File
from app.api.dependencies.auth import get_current_user
from app.infrastructure.database.session import get_db
from sqlalchemy.orm import Session

router = APIRouter()

@router.post("/documents/upload")
async def upload_document(
    file: UploadFile = File(...),
    current_user: str = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Logic to save document and initiate translation will go here
    return {"filename": file.filename, "status": "uploaded"}
