from src.dataset.api import search_recordings
from src.dataset.models import BirdRecording


def main():

    data = search_recordings('sp:"Corvus splendens"')

    bird = BirdRecording.from_api(data["recordings"][0])

    print(bird)


if __name__ == "__main__":
    main()