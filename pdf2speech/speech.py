"""Text-to-speech via pyttsx3 (offline, cross-platform, no API key)."""

from __future__ import annotations

from pathlib import Path

import pyttsx3


class SpeechEngineError(RuntimeError):
    """Raised when no working text-to-speech backend is available."""


def _make_engine(*, rate: int | None = None, volume: float | None = None):
    try:
        engine = pyttsx3.init()
    except Exception as exc:  # pyttsx3 raises driver-specific errors
        raise SpeechEngineError(
            "Could not start a speech engine. On Linux, install espeak "
            "(`sudo apt install espeak`); macOS and Windows have one built in."
        ) from exc
    if rate is not None:
        engine.setProperty("rate", rate)
    if volume is not None:
        engine.setProperty("volume", max(0.0, min(1.0, volume)))
    return engine


def speak(text: str, *, rate: int | None = None, volume: float | None = None) -> None:
    """Read ``text`` aloud through the system's default audio output."""
    engine = _make_engine(rate=rate, volume=volume)
    engine.say(text)
    engine.runAndWait()


def save_audio(
    text: str,
    out_path: str | Path,
    *,
    rate: int | None = None,
    volume: float | None = None,
) -> Path:
    """Render ``text`` to an audio file (WAV) at ``out_path`` and return the path."""
    path = Path(out_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    engine = _make_engine(rate=rate, volume=volume)
    engine.save_to_file(text, str(path))
    engine.runAndWait()
    return path
