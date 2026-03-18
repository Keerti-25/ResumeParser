import pdfplumber

def extract_text_from_pdf(file_path: str) -> str:
    """Extracts text from a given PDF file path."""
    text = ""
    try:
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + "\n"
    except Exception as e:
        print(f"Error extracting PDF text: {e}")
    return text.strip()
