from __future__ import annotations

import librosa
import numpy as np

from src.audio.processor import AudioProcessor
from src.dataset.models import BirdRecording
from src.dataset.storage import DatasetStorage

from .config import SpectrogramConfig


class SpectrogramGenerator:
    """
    Generates Mel spectrograms from processed audio recordings.
    """

    def __init__(
        self,
        storage: DatasetStorage,
        processor: AudioProcessor,
        config: SpectrogramConfig,
    ):
        self.storage = storage
        self.processor = processor
        self.config = config

    def generate(
        self,
        recording: BirdRecording,
    ) -> np.ndarray:
        """
        Generate a Mel spectrogram.

        Returns
        -------
        numpy.ndarray
            Mel spectrogram in decibels.
        """

        sample = self._load_audio(recording)

        return self._generate_mel(sample)

    def _load_audio(
        self,
        recording: BirdRecording,
    ):
        """
        Load the processed audio recording.
        """

        audio_path = self.storage.processed_audio_path(
            recording
        )

        return self.processor.load(
            audio_path
        )

    def _generate_mel(
        self,
        sample,
    ) -> np.ndarray:
        """
        Generate a Mel spectrogram in decibels.
        """

        mel = librosa.feature.melspectrogram(
            y=sample.samples,
            sr=sample.sample_rate,
            n_fft=self.config.n_fft,
            hop_length=self.config.hop_length,
            win_length=self.config.win_length,
            n_mels=self.config.n_mels,
            fmin=self.config.f_min,
            fmax=self.config.f_max,
            power=2.0,
        )

        mel_db = librosa.power_to_db(
            mel,
            ref=np.max,
        )

        return mel_db