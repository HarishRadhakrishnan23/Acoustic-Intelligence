from dataclasses import dataclass, field
from pathlib import Path


@dataclass(slots=True)
class ProcessingReport:

    requested: int = 0

    processed: int = 0
    skipped: int = 0
    failed: int = 0

    elapsed_seconds: float = 0.0

    processed_files: list[Path] = field(
        default_factory=list
    )

    def __str__(self):

        return (
            f"\n"
            f"Processing Report\n"
            f"-----------------\n"
            f"Requested : {self.requested}\n"
            f"Processed : {self.processed}\n"
            f"Skipped   : {self.skipped}\n"
            f"Failed    : {self.failed}\n"
            f"Elapsed   : {self.elapsed_seconds:.2f}s"
        )