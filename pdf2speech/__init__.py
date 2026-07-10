"""pdf2speech — turn a PDF into speech, read aloud or saved as audio."""

from .extract import extract_text
from .speech import speak, save_audio

__all__ = ["extract_text", "speak", "save_audio"]
__version__ = "0.1.0"
