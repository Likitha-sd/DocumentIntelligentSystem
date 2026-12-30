from fastapi import FastAPI, UploadFile, File, HTTPException
from PIL import Image
import io

from backend.database import init_db, save_receipt
from src.ocr.ocr_engine import extract_text
from src.extraction.rule_based import extract_fields

app = FastAPI(
    title="Document Intelligence API",
    description="API for receipt information extraction",
    version="1.0.0"
)


@app.on_event("startup")
def startup():
    init_db()


@app.get("/")
def home():
    return {
        "message": "Document Intelligence API is running"
    }


@app.post("/extract")
async def extract_receipt(file: UploadFile = File(...)):

    if file.content_type not in [
        "image/jpeg",
        "image/png",
        "image/jpg"
    ]:
        raise HTTPException(
            status_code=400,
            detail="Only JPG and PNG images are supported"
        )

    try:
        contents = await file.read()

        image = Image.open(
            io.BytesIO(contents)
        ).convert("RGB")

        # Step 1: OCR
        extracted_text = extract_text(image)

        # Step 2: Field extraction
        result = extract_fields(extracted_text)

        # Step 3: Database storage
        receipt_id = save_receipt(
            file.filename,
            result
        )

        return {
            "receipt_id": receipt_id,
            "filename": file.filename,
            "ocr_text": extracted_text,
            **result
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )