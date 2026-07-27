from dataclasses import dataclass
from pathlib import Path


@dataclass
class DownloadResult:
    path: Path
    downloaded: bool = False
    skipped: bool = False
    failed: bool = False
    error: str | None = None