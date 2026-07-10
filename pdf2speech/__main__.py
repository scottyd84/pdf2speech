"""Command-line entry point: ``python -m pdf2speech book.pdf -o book.wav``."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .extract import extract_text
from .speech import SpeechEngineError, save_audio, speak


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pdf2speech",
        description="Convert a PDF into speech — read it aloud or save it as a WAV file.",
    )
    parser.add_argument("pdf", type=Path, help="Path to the PDF file.")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Save speech to this audio file (WAV) instead of reading it aloud.",
    )
    parser.add_argument("--first", type=int, metavar="N", help="First page to read (1-based).")
    parser.add_argument("--last", type=int, metavar="N", help="Last page to read (inclusive).")
    parser.add_argument(
        "--rate", type=int, metavar="WPM", help="Speech rate in words per minute (default ~200)."
    )
    parser.add_argument(
        "--volume", type=float, metavar="0-1", help="Volume from 0.0 to 1.0 (default 1.0)."
    )
    parser.add_argument(
        "--text-only",
        action="store_true",
        help="Print the extracted text and exit (no speech).",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    try:
        text = extract_text(args.pdf, first=args.first, last=args.last)
    except (FileNotFoundError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if args.text_only:
        print(text)
        return 0

    try:
        if args.output:
            path = save_audio(text, args.output, rate=args.rate, volume=args.volume)
            print(f"Saved speech to {path}")
        else:
            speak(text, rate=args.rate, volume=args.volume)
    except SpeechEngineError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
