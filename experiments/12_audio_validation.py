from pathlib import Path

from src.audio import AudioProcessor
from src.audio.validation import AudioValidator

from src.dataset.models import BirdRecording
from src.dataset.storage import DatasetStorage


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

    recording = BirdRecording(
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

    result = validator.validate(
        recording
    )

    print(result)


if __name__ == "__main__":
    main()