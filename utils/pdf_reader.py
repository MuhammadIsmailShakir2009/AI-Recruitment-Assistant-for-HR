"""
Module 2: PDF Text Extraction
Reads a PDF (resume or job description) and returns cleaned text.
"""
import re
from pypdf import PdfReader


def extract_text_from_pdf(uploaded_file) -> str:
    """
    Extract raw text from an uploaded PDF file (Streamlit UploadedFile or file path).
    """
    reader = PdfReader(uploaded_file)
    pages_text = []
    for page in reader.pages:
        page_text = page.extract_text() or ""
        pages_text.append(page_text)
    return "\n".join(pages_text)


def clean_text(raw_text: str) -> str:
    """
    Basic text cleaning: collapse whitespace, strip weird characters,
    remove excessive blank lines.
    """
    text = raw_text.replace("\x00", " ")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = "\n".join(line.strip() for line in text.split("\n"))
    return text.strip()


def load_and_clean_pdf(uploaded_file) -> str:
    """Convenience wrapper: extract + clean in one call."""
    raw = extract_text_from_pdf(uploaded_file)
    return clean_text(raw)
