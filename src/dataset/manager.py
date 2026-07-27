import time
from concurrent.futures import (
    ThreadPoolExecutor,
    as_completed,
)

from src.dataset.config import DownloadConfig

from .api import search_recordings
from .downloader import BirdDownloader
from .models import BirdRecording
from .report import DownloadReport
from .results import DownloadResult


class DatasetManager:
    """
    High-level interface for downloading datasets.
    """

    def __init__(
        self,
        downloader: BirdDownloader,
    ):
        self.downloader = downloader

    def download_species(
        self,
        scientific_name: str,
        *,
        limit: int = 100,
        config: DownloadConfig | None = None,
    ) -> DownloadReport:
        """
        Download recordings for a species and return a report.
        """
        if config is None:
            config = DownloadConfig()

        start = time.perf_counter()

        recordings = self._collect_recordings(
            scientific_name=scientific_name,
            limit=limit,
        )

        results = self._download_recordings(
            recordings=recordings,
            workers=config.workers,
        )

        elapsed = (
            time.perf_counter()
            - start
        )

        return self._build_report(
            scientific_name=scientific_name,
            requested=limit,
            results=results,
            elapsed_seconds=elapsed,
        )

    def _collect_recordings(
        self,
        scientific_name: str,
        limit: int,
    ) -> list[BirdRecording]:
        """
        Collect recordings from the Xeno-Canto API.
        """

        recordings: list[BirdRecording] = []

        page = 1

        while len(recordings) < limit:

            data = search_recordings(
                f'sp:"{scientific_name}"',
                page=page,
            )

            api_recordings = data["recordings"]

            if not api_recordings:
                break

            for item in api_recordings:

                if len(recordings) >= limit:
                    break

                recordings.append(
                    BirdRecording.from_api(item)
                )

            page += 1

        return recordings

    def _download_recordings(
        self,
        recordings: list[BirdRecording],
        workers: int,
    ) -> list[DownloadResult]:
        """
        Download recordings concurrently.
        """

        results: list[DownloadResult] = []

        with ThreadPoolExecutor(
            max_workers=workers,
        ) as executor:

            futures = [
                executor.submit(
                    self.downloader.download,
                    recording,
                )
                for recording in recordings
            ]

            for future in as_completed(
                futures
            ):
                results.append(
                    future.result()
                )

        return results

    def _build_report(
        self,
        scientific_name: str,
        requested: int,
        results: list[DownloadResult],
        elapsed_seconds: float,
    ) -> DownloadReport:
        """
        Build the final download report.
        """

        report = DownloadReport(
            species=scientific_name,
            requested=requested,
        )

        for result in results:

            report.downloaded_files.append(
                result.path
            )

            if result.downloaded:
                report.downloaded += 1

            elif result.skipped:
                report.skipped += 1

            elif result.failed:
                report.failed += 1

        report.elapsed_seconds = elapsed_seconds

        return report