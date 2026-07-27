from pathlib import Path

from src.dataset.api import search_recordings
from src.dataset.models import BirdRecording
from src.dataset.storage import DatasetStorage


def main():

    data = search_recordings('sp:"Corvus splendens"')

    recording = BirdRecording.from_api(
        data["recordings"][0]
    )

    storage = DatasetStorage(
        Path("data")
    )

    print("Audio:")
    print(storage.audio_path(recording))

    print()

    print("Metadata:")
    print(storage.metadata_path(recording))

    print()

    print("Spectrogram:")
    print(storage.spectrogram_path(recording))

    print()

    print("Features:")
    print(storage.feature_path(recording))

    print()

    print("Embeddings:")
    print(storage.embedding_path(recording))

    print()

    print("Model:")
    print(storage.model_path("bird_classifier.pt"))


if __name__ == "__main__":
    main()