from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.database.connection import get_db
from app.utils.file_handler import save_invoice_file

router = APIRouter()

@router.get("/test")
def test_invoice_route():
    return {
        "message": "Invoice router is working"
    }

@router.get("/database-test")
def database_test(db : Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))

        return {
            "message": "Database connection successfull",
            "status": "connected"
        }
    except Exception as e:
        return {
            "message": "Database connection failed",
            "error": str(e)
        }


@router.post("/upload")
async def upload_invoice(file: UploadFile = File(...)):
    result = await save_invoice_file(file)

    return {
        "message": "Invoice uploaded successfully",
        "status": "success",
        "invoice": result,
    }
