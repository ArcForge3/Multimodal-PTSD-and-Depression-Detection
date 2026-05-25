"""Scoring service."""

from screening_core.inference.predictor import ScreeningPredictor
from screening_core.schemas import to_dict


class ScoringService:
    """Service wrapper for score-only requests."""

    def __init__(self, predictor: ScreeningPredictor | None = None) -> None:
        """Initialize with a predictor."""

        self.predictor = predictor or ScreeningPredictor()

    def score(self, payload) -> dict:
        """Score a request and return a serializable dictionary."""

        return to_dict(self.predictor.predict(payload))

