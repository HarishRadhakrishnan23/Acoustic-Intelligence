from pathlib import Path

from src.audio import (
    AudioProcessor,
    AudioValidationManager,
)
from src.audio.validation import AudioValidator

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

    validator = AudioValidator(
        storage,
        processor,
    )

    manager = AudioValidationManager(
        validator
    )

    recordings = [
        build_recording(),
    ]

    report = manager.validate_recordings(
        recordings
    )

    print(report)


if __name__ == "__main__":
    main()