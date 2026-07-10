"""Pull readable text out of a PDF."""

from __future__ import annotations

import re
from pathlib import Path

from pypdf import PdfReader


def _clean(text: str) -> str:
    """Tidy extracted text so it reads naturally out loud."""
    # Rejoin words split across line breaks with a hyphen: "exam-\nple" -> "example"
    text = re.sub(r"-\n(\w)", r"\1", text)
    # Treat single newlines as spaces, but keep paragraph breaks as sentence pauses.
    text = re.sub(r"\n{2,}", ".\n", text)
    text = re.sub(r"(?<!\n)\n(?!\n)", " ", text)
    # Collapse runs of whitespace.
    text = re.sub(r"[ \t]{2,}", " ", text)
    return text.strip()


def extract_text(
    pdf_path: str | Path,
    *,
    first: int | None = None,
    last: int | None = None,
) -> str:
    """Return the text of a PDF, optionally limited to pages ``first``..``last``.

    Page numbers are 1-based and inclusive. Raises ``FileNotFoundError`` if the
    file is missing and ``ValueError`` if no extractable text is found (e.g. a
    scanned/image-only PDF, which would need OCR).
    """
    path = Path(pdf_path)
    if not path.is_file():
        raise FileNotFoundError(f"No such PDF: {path}")

    reader = PdfReader(str(path))
    total = len(reader.pages)

    start = (first - 1) if first else 0
    stop = last if last else total
    start = max(0, start)
    stop = min(total, stop)
    if start >= stop:
        raise ValueError(f"Page range {first}..{last} is empty for a {total}-page PDF.")

    chunks = [reader.pages[i].extract_text() or "" for i in range(start, stop)]
    text = _clean("\n\n".join(chunks))
    if not text:
        raise ValueError(
            "No extractable text found — this looks like a scanned/image PDF "
            "and would need OCR (e.g. Tesseract), which pdf2speech doesn't do."
        )
    return text
