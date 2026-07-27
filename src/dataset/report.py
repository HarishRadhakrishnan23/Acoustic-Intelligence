from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class DownloadReport:

    species: str

    requested: int

    downloaded: int = 0

    skipped: int = 0

    failed: int = 0

    downloaded_files: list[Path] = field(default_factory=list)

    elapsed_seconds: float = 0.0

    def __str__(self):

        return (
            f"\n"
            f"Download Report\n"
            f"-------------------------\n"
            f"Species     : {self.species}\n"
            f"Requested   : {self.requested}\n"
            f"Downloaded  : {self.downloaded}\n"
            f"Skipped     : {self.skipped}\n"
            f"Failed      : {self.failed}\n"
            f"Elapsed     : {self.elapsed_seconds:.2f} seconds"
        )