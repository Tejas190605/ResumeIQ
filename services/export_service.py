"""
ATS-friendly Resume Export Service (DOCX via python-docx, PDF via zero-dependency PDF 1.4 writer).
Operates strictly in memory — never writes candidate data to disk.
"""

import io
import textwrap
from docx import Document
from docx.shared import Pt


def _sanitize_pdf_text(text: str) -> str:
    """Normalize text to ASCII/WinAnsi-safe characters and escape PDF literal strings."""
    replacements = {
        "\u2013": "-",
        "\u2014": "-",
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2022": "-",
        "\u00a0": " ",
        "\u2192": "->",
        "\u2713": "v",
    }
    for src, dst in replacements.items():
        text = text.replace(src, dst)
    text = text.encode("latin-1", "replace").decode("latin-1")
    return text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def build_resume_export_text(
    parsed_resume: dict,
    enhanced_summary: str = "",
    optimized_bullets: dict | None = None,
) -> dict:
    """Assemble structured resume content for export using session edits."""
    parsed = parsed_resume or {}
    contact = parsed.get("contact_info") or {}
    sections = parsed.get("sections") or {}

    name = contact.get("name") or "Candidate Name"
    if name == "Unknown Candidate":
        name = "Candidate Name"

    contact_parts = []
    emails = contact.get("emails") or []
    phones = contact.get("phones") or []
    urls = contact.get("urls") or []
    if emails:
        contact_parts.append(str(emails[0]))
    if phones:
        contact_parts.append(str(phones[0]))
    if urls:
        contact_parts.append(str(urls[0]))

    summary_text = (enhanced_summary or sections.get("summary") or "").strip()

    raw_bullets = parsed.get("bullets") or []
    opt_map = optimized_bullets or {}
    final_bullets = [opt_map.get(b, b) for b in raw_bullets]

    return {
        "name": name,
        "contact_line": " | ".join(contact_parts),
        "summary": summary_text,
        "experience": (sections.get("experience") or "").strip(),
        "bullets": final_bullets,
        "education": (sections.get("education") or "").strip(),
        "skills": (sections.get("skills") or "").strip(),
    }


def build_resume_docx(
    parsed_resume: dict,
    enhanced_summary: str = "",
    optimized_bullets: dict | None = None,
) -> bytes:
    """Generate an ATS-friendly DOCX resume strictly in memory."""
    data = build_resume_export_text(parsed_resume, enhanced_summary, optimized_bullets)
    doc = Document()

    title_p = doc.add_paragraph()
    title_run = title_p.add_run(data["name"])
    title_run.bold = True
    title_run.font.size = Pt(18)

    if data["contact_line"]:
        cp = doc.add_paragraph(data["contact_line"])
        if cp.runs:
            cp.runs[0].font.size = Pt(10)

    if data["summary"]:
        doc.add_heading("PROFESSIONAL SUMMARY", level=1)
        doc.add_paragraph(data["summary"])

    if data["bullets"]:
        doc.add_heading("KEY HIGHLIGHTS & EXPERIENCE", level=1)
        for bullet in data["bullets"]:
            doc.add_paragraph(bullet, style="List Bullet")
    elif data["experience"]:
        doc.add_heading("EXPERIENCE", level=1)
        for line in data["experience"].splitlines():
            if line.strip():
                doc.add_paragraph(line.strip())

    if data["skills"]:
        doc.add_heading("SKILLS", level=1)
        doc.add_paragraph(data["skills"])

    if data["education"]:
        doc.add_heading("EDUCATION", level=1)
        doc.add_paragraph(data["education"])

    buffer = io.BytesIO()
    doc.save(buffer)
    buffer.seek(0)
    return buffer.getvalue()


def build_resume_pdf(
    parsed_resume: dict,
    enhanced_summary: str = "",
    optimized_bullets: dict | None = None,
) -> bytes:
    """
    Generate a clean, multi-page ATS-friendly PDF resume strictly in memory
    using a zero-dependency PDF 1.4 writer with Helvetica font.
    """
    data = build_resume_export_text(parsed_resume, enhanced_summary, optimized_bullets)

    # Collect styled lines: (text, font_key, font_size, extra_gap)
    styled_lines: list[tuple[str, str, int, int]] = []
    styled_lines.append((data["name"], "F2", 18, 6))
    if data["contact_line"]:
        styled_lines.append((data["contact_line"], "F1", 10, 10))
    else:
        styled_lines.append(("", "F1", 6, 4))

    def add_section(heading: str, body_lines: list[str], is_bullets: bool = False):
        if not body_lines:
            return
        styled_lines.append(("", "F1", 6, 4))
        styled_lines.append((heading, "F2", 11, 4))
        for raw_line in body_lines:
            cleaned = raw_line.strip()
            if not cleaned:
                continue
            prefix = "- " if is_bullets else ""
            wrapped = textwrap.wrap(prefix + cleaned, width=88) or [prefix + cleaned]
            for idx, wline in enumerate(wrapped):
                gap = 2 if idx < len(wrapped) - 1 else 4
                styled_lines.append((wline, "F1", 10, gap))

    if data["summary"]:
        add_section("PROFESSIONAL SUMMARY", data["summary"].splitlines())
    if data["bullets"]:
        add_section("KEY HIGHLIGHTS & EXPERIENCE", data["bullets"], is_bullets=True)
    elif data["experience"]:
        add_section("EXPERIENCE", data["experience"].splitlines())
    if data["skills"]:
        add_section("SKILLS", data["skills"].splitlines())
    if data["education"]:
        add_section("EDUCATION", data["education"].splitlines())

    # Paginate into Letter pages (612 x 792 pt)
    margin_x = 50
    top_y = 742
    bottom_y = 50
    pages_ops: list[list[str]] = [[]]
    y = top_y

    for text, font_key, size, extra_gap in styled_lines:
        step = size + extra_gap
        if y - step < bottom_y:
            pages_ops.append([])
            y = top_y
        if text:
            esc = _sanitize_pdf_text(text)
            pages_ops[-1].append(f"BT /{font_key} {size} Tf {margin_x} {y} Td ({esc}) Tj ET")
        y -= step

    # Assemble PDF objects
    # 1: Catalog, 2: Pages, 3: F1 Helvetica, 4: F2 Helvetica-Bold
    objects: list[bytes] = []
    objects.append(b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n")

    page_obj_ids = []
    content_entries = []
    next_id = 5
    for ops in pages_ops:
        stream_data = "\n".join(ops).encode("latin-1", "replace")
        content_id = next_id
        page_id = next_id + 1
        next_id += 2
        page_obj_ids.append(page_id)
        content_entries.append((content_id, page_id, stream_data))

    kids_str = " ".join(f"{pid} 0 R" for pid in page_obj_ids)
    objects.append(f"2 0 obj\n<< /Type /Pages /Kids [{kids_str}] /Count {len(page_obj_ids)} >>\nendobj\n".encode("ascii"))
    objects.append(b"3 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>\nendobj\n")
    objects.append(b"4 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>\nendobj\n")

    for content_id, page_id, stream_data in content_entries:
        objects.append(
            f"{content_id} 0 obj\n<< /Length {len(stream_data)} >>\nstream\n".encode("ascii")
            + stream_data
            + b"\nendstream\nendobj\n"
        )
        objects.append(
            f"{page_id} 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
            f"/Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> /Contents {content_id} 0 R >>\nendobj\n".encode("ascii")
        )

    out = io.BytesIO()
    out.write(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = [0]
    for obj in objects:
        offsets.append(out.tell())
        out.write(obj)

    xref_offset = out.tell()
    out.write(f"xref\n0 {len(offsets)}\n".encode("ascii"))
    out.write(b"0000000000 65535 f \n")
    for off in offsets[1:]:
        out.write(f"{off:010d} 00000 n \n".encode("ascii"))

    out.write(
        f"trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{xref_offset}\n%%EOF\n".encode("ascii")
    )
    return out.getvalue()
