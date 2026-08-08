"""
DOCX document extraction service using python-docx / docx2txt.
"""

import io
import docx
import docx2txt


def extract_text_from_docx(file_bytes: bytes) -> str:
    """
    Extract text from Word (.docx) byte stream using python-docx and docx2txt fallback.
    Extracts paragraphs, table cells, and bullet items in document order.
    """
    lines = []

    try:
        doc = docx.Document(io.BytesIO(file_bytes))
        
        # Iterate over all element blocks (paragraphs and tables)
        for element in doc.element.body:
            if element.tag.endswith("p"):
                p = docx.text.paragraph.Paragraph(element, doc)
                if p.text.strip():
                    lines.append(p.text.strip())
            elif element.tag.endswith("tbl"):
                tbl = docx.table.Table(element, doc)
                for row in tbl.rows:
                    row_cells = [cell.text.strip() for cell in row.cells if cell.text.strip()]
                    if row_cells:
                        lines.append(" | ".join(dict.fromkeys(row_cells)))  # Deduplicate cell joins
    except Exception:
        # Fallback method: docx2txt
        try:
            raw_text = docx2txt.process(io.BytesIO(file_bytes))
            if raw_text:
                lines = [line.strip() for line in raw_text.split("\n") if line.strip()]
        except Exception as e:
            raise ValueError(f"Failed to extract text from DOCX file: {str(e)}")

    full_text = "\n".join(lines)
    if not full_text.strip():
        raise ValueError("The uploaded DOCX file appears to be empty.")

    return full_text
