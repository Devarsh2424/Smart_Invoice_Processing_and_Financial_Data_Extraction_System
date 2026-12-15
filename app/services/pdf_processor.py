import pymupdf
from pathlib import Path

from app.services.ocr_service import extract_text_from_pdf_ocr

def extract_text_from_pdf(file_path : str):
    pdf_path = Path(file_path)

    if not pdf_path.exists():
        raise FileNotFoundError(
            f"PDF file not found: {file_path}"
        )

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported")

    extracted_pages = []

    try:
        with pymupdf.open(pdf_path) as document:
            if document.is_encrypted:
                raise ValueError(
                    "Password-protected PDFs are not supported yet"
                )

            page_count = len(document)

            for page_number, page in enumerate(document, start=1):
                page_text = page.get_text("text")
                extracted_pages.append({
                    "page_number": page_number,
                    "text": page_text.strip()
                })

    except pymupdf.FileDataError as error:
        raise ValueError("Invalid or corrupted PDF file") from error

    combined_text = "\n\n".join(page["text"] for page in extracted_pages)

    meaningful_text = combined_text.strip()

    needs_ocr = len(meaningful_text) < 20
    
    if needs_ocr:
        ocr_result = extract_text_from_pdf_ocr(str(pdf_path))
        
        ocr_result["needs_ocr"] = True
        
        return ocr_result

    return {
        "filename": pdf_path.name,
        "total_pages": page_count,
        "extracted_text": combined_text,
        "character_count": len(meaningful_text),
        "needs_ocr": False,
        "extraction_method": "pymupdf",
        "pages": extracted_pages,
    }
