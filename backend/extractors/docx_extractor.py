import docx

def extract_text_from_docx(file_path: str) -> str:
    """Extracts text from a given DOCX file path."""
    text = ""
    try:
        doc = docx.Document(file_path)
        for para in doc.paragraphs:
            text += para.text + "\n"
    except Exception as e:
        print(f"Error extracting DOCX text: {e}")
    return text.strip()
