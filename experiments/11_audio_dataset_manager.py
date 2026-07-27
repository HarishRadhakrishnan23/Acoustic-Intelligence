from pathlib import Path

from src.audio import AudioDatasetManager, AudioProcessor
from src.dataset.models import BirdRecording
from src.dataset.storage import DatasetStorage


def build_recording() -> BirdRecording:

    return BirdRecording(
        id="1157333",
        english_name="House Crow",
        genus="Corvus",
        species="splendens",
        country="",
        location="",
        latitude=None,
        longitude=None,
        recording_type="",
        quality="",
        audio_url="",
        spectrograms={},
    )


def main():

    storage = DatasetStorage(
        Path("data")
    )

    processor = AudioProcessor(
        storage
    )

    manager = AudioDatasetManager(
        processor
    )

    recordings = [
        build_recording(),
    ]

    report = manager.process_recordings(
        recordings
    )

    print(report)


if __name__ == "__main__":
    main()