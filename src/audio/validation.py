from pathlib import Path

import librosa

from src.audio.models import AudioSample
from src.dataset.models import BirdRecording
from src.dataset.storage import DatasetStorage

from .processor import AudioProcessor
from .validation_results import ValidationResult


class AudioValidator:
    """
    Validates raw audio recordings before they enter
    the processing pipeline.
    """

    def __init__(
        self,
        storage: DatasetStorage,
        processor: AudioProcessor,
    ):
        self.storage = storage
        self.processor = processor

    def validate(
        self,
        recording: BirdRecording,
    ) -> ValidationResult:
        """
        Validate a single recording.
        """

        input_path = self.storage.audio_path(
            recording
        )

        result = self._check_file_exists(
            input_path
        )

        if result is not None:
            return result

        try:

            sample = self._load_audio(
                input_path
            )

        except Exception as e:

            return ValidationResult(
                file_path=input_path,
                valid=False,
                error=str(e),
            )

        result = self._check_num_samples(
            sample
        )

        if result is not None:
            return result

        result = self._check_audio_buffer(
            sample
        )

        if result is not None:
            return result

        return self._success_result(
            sample
        )

    def _check_file_exists(
        self,
        input_path: Path,
    ) -> ValidationResult | None:
        """
        Verify that the audio file exists.
        """

        if input_path.exists():
            return None

        return ValidationResult(
            file_path=input_path,
            valid=False,
            error="Audio file does not exist.",
        )

    def _load_audio(
        self,
        input_path: Path,
    ) -> AudioSample:
        """
        Load an audio file.
        """

        return self.processor.load(
            input_path
        )

    def _check_num_samples(
        self,
        sample: AudioSample,
    ) -> ValidationResult | None:
        """
        Ensure the recording contains samples.
        """

        if sample.num_samples > 0:
            return None

        return ValidationResult(
            file_path=sample.source_path,
            valid=False,
            error="Audio contains no samples.",
        )

    def _check_audio_buffer(
        self,
        sample: AudioSample,
    ) -> ValidationResult | None:
        """
        Validate the underlying audio array.
        """

        try:
            librosa.util.valid_audio(
                sample.samples
            )
        except Exception as e:
            return ValidationResult(
                file_path=sample.source_path,
                valid=False,
                error=str(e),
            )

        return None

    def _success_result(
        self,
        sample: AudioSample,
    ) -> ValidationResult:
        """
        Build a successful validation result.
        """

        return ValidationResult(
            file_path=sample.source_path,
            valid=True,
            duration_seconds=sample.duration_seconds,
            sample_rate=sample.sample_rate,
            num_samples=sample.num_samples,
        )