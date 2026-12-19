"""Read text from PDF / TXT / MD files or raw notes."""
from __future__ import annotations
import io
import re
from pathlib import Path


def clean_text(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"-\n(\w)", r"\1", text)          # de-hyphenate line breaks
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def read_pdf(source) -> str:
    """`source` may be a path or a file-like object (e.g. Streamlit upload)."""
    from pypdf import PdfReader
    reader = PdfReader(source)
    pages = []
    for page in reader.pages:
        try:
            pages.append(page.extract_text() or "")
        except Exception:
            continue
    text = "\n\n".join(pages)
    if not text.strip():
        raise ValueError("No text found in the PDF (it may be a scanned image; run OCR first).")
    return clean_text(text)


def read_any(name: str, data: bytes) -> str:
    ext = Path(name).suffix.lower()
    if ext == ".pdf":
        return read_pdf(io.BytesIO(data))
    return clean_text(data.decode("utf-8", errors="ignore"))


def read_path(path: str) -> str:
    p = Path(path)
    return read_any(p.name, p.read_bytes())
