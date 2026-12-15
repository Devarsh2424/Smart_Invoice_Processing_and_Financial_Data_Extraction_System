import pymupdf
import pytesseract

from PIL import Image
from pathlib import Path
from io import BytesIO

TESSERACT_PATH = Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe")

if TESSERACT_PATH.exists():
    pytesseract.pytesseract.tesseract_cmd = str(TESSERACT_PATH)

def extract_text_from_image(image: Image.Image) -> str:
    try:
        text = pytesseract.image_to_string(
            image,
            lang="eng",
            config="--psm 6"
        )

        return text.strip()

    except pytesseract.TesseractNotFoundError:
        raise RuntimeError("Tesseract OCR engine is not installed or configured")

    except pytesseract.TesseractError as error:
        raise RuntimeError(f"OCR processing failed: {error}")


def extract_text_from_pdf_ocr(file_path : str):
    pdf_path = Path(file_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF file not found: {file_path}")

    extracted_pages = []

    try:
        with pymupdf.open(pdf_path) as document:

            if document.is_encrypted:
                raise ValueError("Password-protected PDFs are not supported")

            for page_number, page in enumerate(document, start=1):

                # Render PDF page at 2x resolution
                pixmap = page.get_pixmap(matrix=pymupdf.Matrix(2, 2), alpha=False)

                # Convert rendered page into a PIL image
                image = Image.open(BytesIO(pixmap.tobytes("png")))

                page_text = extract_text_from_image(image)

                extracted_pages.append({"page_number": page_number, "text": page_text})

    except pymupdf.FileDataError as error:
        raise ValueError("Invalid or corrupted PDF file") from error

    combined_text = "\n\n".join(page["text"] for page in extracted_pages)

    return {
        "filename": pdf_path.name,
        "total_pages": len(extracted_pages),
        "extracted_text": combined_text,
        "character_count": len(combined_text.strip()),
        "extraction_method": "tesseract_ocr",
        "pages": extracted_pages,
    }
