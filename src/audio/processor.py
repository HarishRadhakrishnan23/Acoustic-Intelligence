from pathlib import Path

import librosa
import soundfile as sf

from src.dataset.models import BirdRecording
from src.dataset.storage import DatasetStorage

from .config import AudioProcessingConfig
from .models import AudioSample
from .results import ProcessingResult


class AudioProcessor:
    """
    Handles loading, processing and saving audio.
    """

    def __init__(
        self,
        storage: DatasetStorage,
        config: AudioProcessingConfig | None = None,
    ):
        self.storage = storage

        if config is None:
            config = AudioProcessingConfig()

        self.config = config

    def load(
        self,
        path: Path,
    ) -> AudioSample:
        """
        Load an audio file.
        """

        samples, sample_rate = librosa.load(
            path,
            sr=None,
            mono=False,
        )

        return AudioSample(
            samples=samples,
            sample_rate=sample_rate,
            source_path=path,
        )

    def process(
        self,
        sample: AudioSample,
    ) -> AudioSample:
        """
        Apply preprocessing.
        """

        samples = sample.samples
        sample_rate = sample.sample_rate

        if self.config.mono:

            samples = librosa.to_mono(
                samples
            )

        if sample_rate != self.config.target_sample_rate:

            samples = librosa.resample(
                samples,
                orig_sr=sample_rate,
                target_sr=self.config.target_sample_rate,
            )

            sample_rate = self.config.target_sample_rate

        if self.config.normalize:

            samples = librosa.util.normalize(
                samples
            )

        return AudioSample(
            samples=samples,
            sample_rate=sample_rate,
            source_path=sample.source_path,
        )

    def save(
        self,
        sample: AudioSample,
        recording: BirdRecording,
    ) -> Path:
        """
        Save processed audio.
        """

        output_path = self.storage.processed_audio_path(
            recording
        )

        sf.write(
            output_path,
            sample.samples,
            sample.sample_rate,
        )

        return output_path

    def process_file(
        self,
        recording: BirdRecording,
    ) -> ProcessingResult:
        """
        Process a single recording from raw to processed audio.
        """

        input_path = self.storage.audio_path(recording)
        output_path = self.storage.processed_audio_path(recording)

        if output_path.exists():
            return ProcessingResult(
                input_path=input_path,
                output_path=output_path,
                skipped=True,
        )

        try:

            sample = self.load(
                input_path
            )

            processed_sample = self.process(
                sample
            )

            output_path = self.save(
                processed_sample,
                recording,
            )

            return ProcessingResult(
                input_path=input_path,
                output_path=output_path,
                processed=True,
            )

        except Exception as e:

            return ProcessingResult(
                input_path=input_path,
                output_path=self.storage.processed_audio_path(
                    recording
                ),
                failed=True,
                error=str(e),
            )