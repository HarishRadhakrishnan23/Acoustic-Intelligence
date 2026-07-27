from dataclasses import dataclass, field
from pathlib import Path


@dataclass(slots=True)
class ValidationReport:

    requested: int = 0

    valid: int = 0

    invalid: int = 0

    elapsed_seconds: float = 0.0

    invalid_files: list[Path] = field(
        default_factory=list
    )

    def __str__(self):

        return (
            f"\n"
            f"Validation Report\n"
            f"-----------------\n"
            f"Requested : {self.requested}\n"
            f"Valid     : {self.valid}\n"
            f"Invalid   : {self.invalid}\n"
            f"Elapsed   : {self.elapsed_seconds:.2f}s"
        )