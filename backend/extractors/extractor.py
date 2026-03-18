import os
from .pdf_extractor import extract_text_from_pdf
from .docx_extractor import extract_text_from_docx

def extract_text(file_path: str) -> str:
    """Routes the file to the appropriate extractor based on extension."""
    _, ext = os.path.splitext(file_path)
    ext = ext.lower()

    if ext == '.pdf':
        return extract_text_from_pdf(file_path)
    elif ext == '.docx':
        return extract_text_from_docx(file_path)
    else:
        raise ValueError(f"Unsupported file format: {ext}")
