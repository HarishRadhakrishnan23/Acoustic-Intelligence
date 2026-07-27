from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class ProcessingResult:
    """
    Result of processing a single audio file.
    """

    input_path: Path
    output_path: Path

    processed: bool = False
    skipped: bool = False
    failed: bool = False

    error: str | None = None