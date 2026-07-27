from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class ValidationResult:
    """
    Result of validating a single audio file.
    """

    file_path: Path

    valid: bool = False

    error: str | None = None

    duration_seconds: float = 0.0

    sample_rate: int = 0

    num_samples: int = 0