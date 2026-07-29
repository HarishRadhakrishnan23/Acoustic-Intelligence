from pathlib import Path

from .models import BirdRecording


class DatasetStorage:
    """
    Central authority for dataset storage.

    Responsible only for constructing filesystem paths.
    """

    def __init__(self, root_directory: Path):
        self.root_directory = root_directory

        self.raw_directory = root_directory / "raw"
        self.processed_directory = root_directory / "processed"
        self.metadata_directory = root_directory / "metadata"
        self.spectrogram_directory = root_directory / "spectrograms"
        self.feature_directory = root_directory / "features"
        self.embedding_directory = root_directory / "embeddings"
        self.model_directory = root_directory / "models"

        self._create_directories()

    def _create_directories(self):
        """
        Create all top-level project directories.
        """

        directories = [
            self.raw_directory,
            self.processed_directory,
            self.metadata_directory,
            self.spectrogram_directory,
            self.feature_directory,
            self.embedding_directory,
            self.model_directory,
        ]

        for directory in directories:
            directory.mkdir(
                parents=True,
                exist_ok=True,
            )

    def _taxonomy_directory(
        self,
        base_directory: Path,
        recording: BirdRecording,
    ) -> Path:
        """
        Create and return the taxonomy directory for a recording.
        """

        directory = (
            base_directory
            / recording.taxonomy_path
        )

        directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        return directory

    def audio_path(
        self,
        recording: BirdRecording,
    ) -> Path:
        """
        Path to the raw audio recording.
        """

        directory = self._taxonomy_directory(
            self.raw_directory,
            recording,
        )

        return directory / recording.audio_filename

    def processed_audio_path(
        self,
        recording: BirdRecording,
    ) -> Path:
        """
        Path to the processed audio recording.
        Processed audio is always stored as WAV, regardless of the original source format.
        """

        directory = self._taxonomy_directory(
            self.processed_directory,
            recording,
        )

        filename = f"{recording.id}.wav"

        return directory / filename

    def metadata_path(
        self,
        recording: BirdRecording,
    ) -> Path:
        """
        Path to the recording metadata.
        """

        directory = self._taxonomy_directory(
            self.metadata_directory,
            recording,
        )

        return directory / f"{recording.id}.json"

    def spectrogram_path(
        self,
        recording: BirdRecording,
        spectrogram_type: str,
    ) -> Path:
        """
        Path to the spectrogram PNG.
        """

        directory = self._taxonomy_directory(
            self.spectrogram_directory / spectrogram_type / "png",
            recording,
        )

        return directory / f"{recording.id}.png"

    def spectrogram_numpy_path(
        self,
        recording: BirdRecording,
        spectrogram_type: str,
    ) -> Path:
        """
        Path to the spectrogram Numpy array.
        """

        directory = self._taxonomy_directory(
            self.spectrogram_directory / spectrogram_type / "numpy",
            recording,
        )

        return directory / f"{recording.id}.npy"

    def feature_path(
        self,
        recording: BirdRecording,
    ) -> Path:
        """
        Path to extracted features.
        """

        directory = self._taxonomy_directory(
            self.feature_directory,
            recording,
        )

        return directory / f"{recording.id}.npy"

    def embedding_path(
        self,
        recording: BirdRecording,
    ) -> Path:
        """
        Path to learned embeddings.
        """

        directory = self._taxonomy_directory(
            self.embedding_directory,
            recording,
        )

        return directory / f"{recording.id}.pt"

    def model_path(
        self,
        filename: str,
    ) -> Path:
        """
        Path to a trained model.
        """

        return self.model_directory / filename

    