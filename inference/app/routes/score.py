"""Score route helper."""

from inference.app.services.scoring_service import ScoringService


def score_payload(payload) -> dict:
    """Return score response."""

    return ScoringService().score(payload)

