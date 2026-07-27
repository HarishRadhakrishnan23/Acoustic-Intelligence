from src.dataset.api import search_recordings
from src.dataset.models import BirdRecording


def main():
    data = search_recordings('sp:"Corvus splendens"')

    recording = BirdRecording.from_api(
        data["recordings"][0]
    )

    print("Display Name:")
    print(recording.display_name)

    print()

    print("Scientific Name:")
    print(recording.scientific_name)

    print()

    print("Taxonomy Path:")
    print(recording.taxonomy_path)

    print()

    print("Audio Filename:")
    print(recording.audio_filename)

    print()

    print("String Representation:")
    print(recording)


if __name__ == "__main__":
    main()