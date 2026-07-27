from pathlib import Path

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from .logger import DatasetLogger
from .models import BirdRecording
from .results import DownloadResult
from .storage import DatasetStorage


class BirdDownloader:
    """
    Downloads bird recordings from Xeno-Canto.
    """

    def __init__(
        self,
        storage: DatasetStorage,
        logger: DatasetLogger,
        timeout: int = 30,
    ):
        self.storage = storage
        self.logger = logger
        self.timeout = timeout

        self.session = requests.Session()

        retry_strategy = Retry(
            total=3,
            backoff_factor=1,
            status_forcelist=[
                429,
                500,
                502,
                503,
                504,
            ],
            allowed_methods=["GET"],
        )

        adapter = HTTPAdapter(
            max_retries=retry_strategy
        )

        self.session.mount(
            "http://",
            adapter,
        )

        self.session.mount(
            "https://",
            adapter,
        )

    def __enter__(self):
        return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):
        self.close()

    def download(
        self,
        recording: BirdRecording,
    ) -> DownloadResult:

        file_path = self.storage.audio_path(
            recording
        )

        if file_path.exists():

            result = DownloadResult(
                path=file_path,
                skipped=True,
            )

            self.logger.download_skipped(
                result
            )

            return result

        self.logger.download_started(
            recording
        )

        try:

            with self.session.get(
                recording.audio_url,
                stream=True,
                timeout=self.timeout,
            ) as response:

                response.raise_for_status()

                with open(
                    file_path,
                    "wb",
                ) as file:

                    for chunk in response.iter_content(
                        chunk_size=8192
                    ):

                        if chunk:
                            file.write(chunk)

            result = DownloadResult(
                path=file_path,
                downloaded=True,
            )

            self.logger.download_success(
                result
            )

            return result

        except Exception as e:

            result = DownloadResult(
                path=file_path,
                failed=True,
                error=str(e),
            )

            self.logger.download_failed(
                result
            )

            return result

    def close(self):
        """
        Close the HTTP session.
        """
        self.session.close()