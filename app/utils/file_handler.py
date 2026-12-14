import os
import uuid

from pathlib import Path
from fastapi import UploadFile , HTTPException
from app.core.config import settings

UPLOAD_DIR = Path("Uploads")

ALLOWED_EXTENSIONS = {".pdf", ".jpg", ".jpeg", ".png"}

SIGNATURES = {
    ".pdf": [b"%PDF-"],
    ".jpg": [b"\xff\xd8\xff"],
    ".jpeg": [b"\xff\xd8\xff"],
    ".png": [b"\x89PNG\r\n\x1a\n"],
}

async def save_invoice_file(file: UploadFile):

    if not file.filename:
        raise HTTPException(status_code=400, detail="Filename is missing")

    original_name = Path(file.filename).name

    extension = Path(original_name).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="Unsupported file format")

    max_size = settings.MAX_UPLOAD_SIZE_MB * 1024 * 1024

    file_content = await file.read(max_size + 1)

    await file.seek(0)

    if len(file_content) > max_size:
        raise HTTPException(status_code=413, detail="File exceeds maximum upload size")

    if not file_content:
        raise HTTPException(status_code=400, detail="Uploaded file is empty")

    valid_signature = any(
        file_content.startswith(signature) for signature in SIGNATURES[extension]
    )

    if not valid_signature:
        raise HTTPException(
            status_code=400, detail="File content does not match its extension"
        )

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    unique_filename = f"{uuid.uuid4().hex}{extension}"

    file_path = UPLOAD_DIR / unique_filename

    try:
        with open(file_path, "xb") as buffer:
            buffer.write(file_content)

    except OSError:
        raise HTTPException(status_code=500, detail="Unable to save uploaded file")

    return {
        "original_filename": original_name,
        "stored_filename": unique_filename,
        "file_path": str(file_path),
        "file_size": len(file_content),
    }
