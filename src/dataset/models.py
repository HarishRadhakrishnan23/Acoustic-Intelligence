from dataclasses import dataclass
from pathlib import Path

@dataclass
class BirdRecording:
    """
    Represents a single Xeno-Canto recording.
    """

    id: str

    english_name: str
    genus: str
    species: str

    country: str
    location: str

    latitude: float
    longitude: float

    recording_type: str
    quality: str

    audio_url: str
    spectrograms: dict

    @classmethod
    def from_api(cls, data: dict):
        """
        Create a BirdRecording from the raw API response.
        """

        return cls(
            id=data["id"],

            english_name=data["en"],
            genus=data["gen"],
            species=data["sp"],

            country=data["cnt"],
            location=data["loc"],

            latitude=float(data["lat"]),
            longitude=float(data["lon"]),

            recording_type=data["type"],
            quality=data["q"],

            audio_url=data["file"],
            spectrograms=data["sono"],
        )

    def __str__(self):
        return (
            f"{self.display_name} "
            f"- {self.country} "
            f"[Quality {self.quality}]"
        )

    @property
    def scientific_name(self) -> str:
        return f"{self.genus} {self.species}"

    @property
    def taxonomy_path(self) -> Path:
        return Path(self.genus) / self.species

    @property
    def audio_filename(self) -> str:
        return f"{self.id}.mp3"

    @property
    def display_name(self) -> str:
        return f"{self.english_name} ({self.scientific_name})"