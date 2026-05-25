"""Multitask model wrapper."""

from screening_core.models.fusion import LateFusionMLP


class MultitaskScreeningModel(LateFusionMLP):
    """Fusion model with multitask screening outputs."""

