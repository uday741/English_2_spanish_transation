from minio import Minio
from app.infrastructure.config import settings
import io

class MinIOStorage:
    def __init__(self):
        self.client = Minio(
            "minio:9000",
            access_key=settings.MINIO_ACCESS_KEY,
            secret_key=settings.MINIO_SECRET_KEY,
            secure=False
        )
        self.bucket = "documents"
        self._ensure_bucket()

    def _ensure_bucket(self):
        if not self.client.bucket_exists(self.bucket):
            self.client.make_bucket(self.bucket)

    def upload(self, filename: str, content: bytes):
        self.client.put_object(
            self.bucket,
            filename,
            io.BytesIO(content),
            length=len(content),
            content_type="text/html"
        )
