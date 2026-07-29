from dataclasses import dataclass


@dataclass(slots=True)
class SpectrogramConfig:
    """
    Configuration for generating Mel spectrograms.
    """

    sample_rate: int = 16_000

    n_fft: int = 2_048

    hop_length: int = 512

    win_length: int | None = None

    n_mels: int = 128

    f_min: float = 0.0

    f_max: float | None = None

    save_png: bool = True

    save_numpy: bool = True