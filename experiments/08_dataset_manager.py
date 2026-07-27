from pathlib import Path

from src.dataset.downloader import BirdDownloader
from src.dataset.logger import DatasetLogger
from src.dataset.manager import DatasetManager
from src.dataset.storage import DatasetStorage
from src.dataset.config import DownloadConfig


def main():

    storage = DatasetStorage(
        Path("data")
    )

    logger = DatasetLogger()

    with BirdDownloader(
        storage=storage,
        logger=logger,
        timeout=30,
    ) as downloader:

        manager = DatasetManager(
            downloader
        )

        config = DownloadConfig(
            workers=8,
        )
        report = manager.download_species(
            "Corvus splendens",
            limit=25,
            config=config,
        )

        print()

        print(report)

        print()

        print("Downloaded Files")
        print("----------------")

        for file in report.downloaded_files:
            print(file)


if __name__ == "__main__":
    main()