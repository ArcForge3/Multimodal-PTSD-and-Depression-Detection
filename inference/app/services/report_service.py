"""Report service."""

from inference.app.services.scoring_service import ScoringService
from screening_core.reporting.generator import generate_candidate_report


class ReportService:
    """Service wrapper for score plus report requests."""

    def __init__(self, scoring: ScoringService | None = None) -> None:
        """Initialize with scoring service."""

        self.scoring = scoring or ScoringService()

    def report(self, payload) -> dict:
        """Score, safety-gate, and generate or block a report."""

        screening = self.scoring.predictor.predict(payload)
        return {"screening": self.scoring.score(payload), "report_result": generate_candidate_report(screening)}

