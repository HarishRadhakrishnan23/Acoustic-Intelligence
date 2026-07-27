from time import perf_counter

from src.dataset.models import BirdRecording

from .validation import AudioValidator
from .validation_report import ValidationReport


class AudioValidationManager:
    """
    High-level orchestration for validating a collection
    of audio recordings.
    """

    def __init__(
        self,
        validator: AudioValidator,
    ):
        self.validator = validator

    def validate_recordings(
        self,
        recordings: list[BirdRecording],
    ) -> ValidationReport:
        """
        Validate a collection of recordings.
        """

        report = ValidationReport()

        report.requested = len(recordings)

        start = perf_counter()

        for recording in recordings:

            result = self.validator.validate(
                recording
            )

            if result.valid:
                report.valid += 1

            else:
                report.invalid += 1
                report.invalid_files.append(
                    result.file_path
                )

        report.elapsed_seconds = (
            perf_counter() - start
        )

        return report