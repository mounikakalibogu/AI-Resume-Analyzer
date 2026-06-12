import os

from backend.utils.pdf_extractor import extract_pdf_text
from backend.utils.docx_extractor import extract_docx_text

def parse_resume(filepath):

    extension = os.path.splitext(filepath)[1].lower()

    if extension == ".pdf":
        return extract_pdf_text(filepath)

    elif extension == ".docx":
        return extract_docx_text(filepath)

    return ""