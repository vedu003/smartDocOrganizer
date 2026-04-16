from fastapi import APIRouter, UploadFile, File
import shutil
import os

from app.services.ocr import extract_text
from app.services.classifier import classify
from app.services.extractor import extract_expiry

router = APIRouter(prefix="/api")

UPLOAD_DIR = "data"

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    os.makedirs(UPLOAD_DIR, exist_ok=True)

    safe_filename = file.filename.replace(" ", "_")
    file_path = os.path.join(UPLOAD_DIR, safe_filename)

    print("Saving file at:", file_path)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # OCR
    text = extract_text(file_path)

    # Classification
    doc_type = classify(text)

    # Expiry extraction
    expiry = extract_expiry(text)

    return {
        "filename": file.filename,
        "type": doc_type,
        "expiry": expiry,
        "text": text[:500]  # preview
    }