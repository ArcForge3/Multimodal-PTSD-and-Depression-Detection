"""Safety service."""

from screening_core.clinical.safety import evaluate_safety


class SafetyService:
    """Service wrapper for safety evaluation."""

    def evaluate(self, questionnaire_summary: dict, transcript=None) -> dict:
        """Evaluate safety flags."""

        flags = evaluate_safety(questionnaire_summary, transcript)
        return flags.model_dump() if hasattr(flags, "model_dump") else flags.__dict__

