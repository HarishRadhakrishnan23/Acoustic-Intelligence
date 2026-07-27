from pathlib import Path

from src.audio import AudioProcessor
from src.dataset.models import BirdRecording
from src.dataset.storage import DatasetStorage


def main():

    storage = DatasetStorage(
        Path("data")
    )

    processor = AudioProcessor(
        storage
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

    result = processor.process_file(
        recording
    )

    print("\nProcessing Result")
    print("-----------------")

    if result.processed:
        print("Status      : Processed")
        print(f"Input File  : {result.input_path}")
        print(f"Output File : {result.output_path}")

    elif result.failed:
        print("Status      : Failed")
        print(f"Input File  : {result.input_path}")
        print(f"Error       : {result.error}")

    elif result.skipped:
        print("Status      : Skipped")
        print(f"Input File  : {result.input_path}")
        print(f"Output File : {result.output_path}")


if __name__ == "__main__":
    main()