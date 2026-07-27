from dataclasses import dataclass


@dataclass(slots=True)
class DownloadConfig:
    """
    Configuration for dataset downloads.
    """

    workers: int = 4