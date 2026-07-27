from dataclasses import dataclass


@dataclass(slots=True)
class AudioProcessingConfig:
    """
    Configuration for audio processing.
    """

    target_sample_rate: int = 16000
    mono: bool = True
    normalize: bool = True