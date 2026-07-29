from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class SpectrogramResult:
    """
    Result of generating a spectrogram.
    """

    input_path: Path

    png_path: Path | None = None

    numpy_path: Path | None = None

    generated: bool = False

    skipped: bool = False

    failed: bool = False

    error: str | None = None