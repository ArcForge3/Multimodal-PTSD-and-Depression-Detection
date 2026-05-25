"""Application dependencies."""

from screening_core.inference.predictor import ScreeningPredictor


def get_predictor() -> ScreeningPredictor:
    """Return the shared predictor dependency."""

    return ScreeningPredictor()

