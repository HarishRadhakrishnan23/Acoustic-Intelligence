from time import perf_counter

from .processor import AudioProcessor
from .report import ProcessingReport


class AudioDatasetManager:
    """
    High-level orchestration for batch audio processing.
    """

    def __init__(
        self,
        processor: AudioProcessor,
    ):
        self.processor = processor

    def process_recordings(
        self,
        recordings,
    ) -> ProcessingReport:
        """
        Process a collection of BirdRecording objects.
        """

        report = ProcessingReport()

        report.requested = len(recordings)

        start = perf_counter()

        for recording in recordings:

            result = self.processor.process_file(
                recording
            )

            if result.processed:
                report.processed += 1
                report.processed_files.append(
                    result.output_path
                )

            elif result.skipped:
                report.skipped += 1

            elif result.failed:
                report.failed += 1

        report.elapsed_seconds = (
            perf_counter() - start
        )

        return report