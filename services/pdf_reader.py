"""
PDF document extraction service using pdfplumber.
"""

import io
import pdfplumber


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """
    Extract full text from PDF byte stream using pdfplumber.
    Handles layout mode and falls back to simple text extraction if needed.
    """
    extracted_text = []

    try:
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            for page in pdf.pages:
                text = page.extract_text(layout=False) or page.extract_text()
                if text:
                    extracted_text.append(text)
    except Exception as e:
        raise ValueError(f"Failed to extract text from PDF: {str(e)}")

    full_text = "\n\n".join(extracted_text)
    if not full_text.strip():
        raise ValueError("The uploaded PDF appears to be empty or an image-only scanned PDF without selectable text.")

    return full_text
