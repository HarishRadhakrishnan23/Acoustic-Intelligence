from pathlib import Path

from src.dataset.api import search_recordings
from src.dataset.downloader import BirdDownloader
from src.dataset.models import BirdRecording


def main():

    data = search_recordings('sp:"Corvus splendens"')

    bird = BirdRecording.from_api(
        data["recordings"][0]
    )

    downloader = BirdDownloader(
        Path("data/raw")
    )

    saved_file = downloader.download(bird)

    print()
    print("Downloaded to:")
    print(saved_file)


if __name__ == "__main__":
    main()