"""Emotion pretraining dataset adapter placeholder."""

from screening_core.data.datasets.base import BaseDatasetAdapter


class EmotionPretrainingAdapter(BaseDatasetAdapter):
    """Adapter grouping Aff-Wild2, MSP-Podcast, IEMOCAP, RAVDESS, and CREMA-D."""

    name = "emotion_pretraining"

