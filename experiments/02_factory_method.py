from src.dataset.api import search_recordings
from src.dataset.models import BirdRecording


def main():

    data = search_recordings('sp:"Corvus splendens"')

    first_recording = data["recordings"][0]

    bird = BirdRecording.from_api(first_recording)

    print("\nBird Object")
    print("-" * 40)

    print("ID:", bird.id)
    print("English Name:", bird.english_name)
    print("Scientific Name:", bird.genus, bird.species)
    print("Country:", bird.country)
    print("Location:", bird.location)
    print("Quality:", bird.quality)
    print("Type:", bird.recording_type)
    print("Latitude:", bird.latitude)
    print("Longitude:", bird.longitude)
    print("Audio:", bird.audio_url)

if __name__ == "__main__":
    main()