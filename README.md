# pdf2speech

Day 91 of the *100 Days of Code* portfolio stretch.

A small Python command-line tool that takes a PDF file and converts it into speech —
either read aloud through your speakers, or rendered to a WAV audio file you can keep.

Text is pulled from the PDF with [`pypdf`](https://pypi.org/project/pypdf/) and cleaned
up so it reads naturally (hyphenated line-breaks rejoined, paragraph breaks turned into
pauses). Speech is produced offline with [`pyttsx3`](https://pypi.org/project/pyttsx3/) —
no API key and no network needed.

## Usage

```sh
# Read a PDF aloud
./run.sh mybook.pdf

# Save it as an audio file instead
./run.sh mybook.pdf -o mybook.wav

# Just pages 5–10, a bit slower
./run.sh mybook.pdf --first 5 --last 10 --rate 160

# Dump the extracted text without speaking
./run.sh mybook.pdf --text-only
```

Or with the module directly:

```sh
uv run python -m pdf2speech mybook.pdf -o out.wav
```

### Options

| Flag | Meaning |
|------|---------|
| `-o, --output FILE` | Save speech to a WAV file instead of playing it. |
| `--first N` / `--last N` | Limit to a page range (1-based, inclusive). |
| `--rate WPM` | Speech rate in words per minute (default ~200). |
| `--volume 0-1` | Output volume (default 1.0). |
| `--text-only` | Print the extracted text and exit. |

## Notes

- **Scanned / image-only PDFs** have no embedded text, so there's nothing to read;
  pdf2speech reports this rather than producing silence. OCR (e.g. Tesseract) would be
  needed and is out of scope.
- On Linux, `pyttsx3` speaks through **espeak** — install it if it's missing:
  `sudo apt install espeak`. macOS uses the built-in `nsss` voices; Windows uses SAPI5.

## Development

```sh
uv sync
uv run pytest
```
