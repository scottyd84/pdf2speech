"""Tests for text extraction — build a tiny PDF on the fly with pypdf, no fixtures."""

from pathlib import Path

import pytest
from pypdf import PdfWriter

from pdf2speech.extract import _clean, extract_text


def _write_blank_pdf(path: Path, pages: int = 1) -> Path:
    writer = PdfWriter()
    for _ in range(pages):
        writer.add_blank_page(width=200, height=200)
    with path.open("wb") as fh:
        writer.write(fh)
    return path


def test_clean_rejoins_hyphenated_linebreaks():
    assert _clean("exam-\nple") == "example"


def test_clean_single_newline_becomes_space():
    assert _clean("hello\nworld") == "hello world"


def test_clean_paragraph_break_becomes_pause():
    # Paragraph break -> a period so TTS pauses; the newline itself collapses to a space.
    assert _clean("one\n\ntwo") == "one. two"


def test_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        extract_text(tmp_path / "nope.pdf")


def test_image_only_pdf_raises(tmp_path):
    pdf = _write_blank_pdf(tmp_path / "blank.pdf")
    with pytest.raises(ValueError, match="No extractable text"):
        extract_text(pdf)


def test_empty_page_range_raises(tmp_path):
    pdf = _write_blank_pdf(tmp_path / "two.pdf", pages=2)
    with pytest.raises(ValueError, match="empty"):
        extract_text(pdf, first=5, last=6)
