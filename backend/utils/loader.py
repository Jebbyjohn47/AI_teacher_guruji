import os
from pathlib import Path
from typing import List

UPLOAD_DIR = Path("data/books")


def save_uploaded_pdf(file, filename: str) -> str:
    """
    Saves the uploaded PDF to the books directory.
    """
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    file_path = UPLOAD_DIR / filename
    with open(file_path, "wb") as f:
        f.write(file.read())
    return str(file_path)


def list_pdfs() -> List[str]:
    """
    Lists all uploaded PDF book filenames.
    """
    if not UPLOAD_DIR.exists():
        return []
    return [f.name for f in UPLOAD_DIR.glob("*.pdf")]


def get_pdf_path(book_name: str) -> str:
    """
    Gets the absolute path of a specific book.
    """
    return str(UPLOAD_DIR / book_name)


def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Extracts and returns the text from a PDF file.
    """
    try:
        import fitz  # PyMuPDF
    except ImportError:
        raise ImportError("Please install PyMuPDF with `pip install pymupdf`")

    doc = fitz.open(pdf_path)
    text = "\n".join(page.get_text() for page in doc)
    doc.close()
    return text
