from dataclasses import dataclass
from pathlib import Path

import numpy as np


@dataclass(slots=True)
class AudioSample:
    """
    Represents an audio recording loaded into memory.

    Attributes
    ----------
    samples:
        Audio waveform.

        Mono:
            shape = (num_samples,)

        Stereo / Multi-channel:
            shape = (num_channels, num_samples)
    sample_rate:
        Sampling rate in Hz.
    source_path:
        Original file location.
    """

    samples: np.ndarray
    sample_rate: int
    source_path: Path

    @property
    def num_channels(self) -> int:
        """
        Number of audio channels.
        """

        if self.samples.ndim == 1:
            return 1

        return self.samples.shape[0]

    @property
    def num_samples(self) -> int:
        """
        Number of samples per channel.
        """

        return self.samples.shape[-1]

    @property
    def duration_seconds(self) -> float:
        """
        Duration of the recording in seconds.
        """

        return self.num_samples / self.sample_rate

    @property
    def is_mono(self) -> bool:
        """
        True if the recording contains a single channel.
        """

        return self.num_channels == 1

    @property
    def is_stereo(self) -> bool:
        """
        True if the recording contains exactly two channels.
        """

        return self.num_channels == 2

    def __str__(self) -> str:
        return (
            "AudioSample("
            f"channels={self.num_channels}, "
            f"samples={self.num_samples}, "
            f"sample_rate={self.sample_rate}, "
            f"duration={self.duration_seconds:.2f}s"
            ")"
        )