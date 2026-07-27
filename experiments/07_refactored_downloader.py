from pathlib import Path

from src.dataset.api import search_recordings
from src.dataset.downloader import BirdDownloader
from src.dataset.models import BirdRecording
from src.dataset.storage import DatasetStorage


def main():

    data = search_recordings(
        'sp:"Corvus splendens"'
    )

    recording = BirdRecording.from_api(
        data["recordings"][0]
    )

    storage = DatasetStorage(
        Path("data")
    )

    downloader = BirdDownloader(
        storage
    )

    downloaded_file = downloader.download(
        recording
    )

    print()

    print("Downloaded File:")

    print(downloaded_file)


if __name__ == "__main__":
    main()