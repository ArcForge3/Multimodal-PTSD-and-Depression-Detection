"""Text branch encoder."""

from __future__ import annotations

from screening_core.models.base import BranchOutput
from screening_core.preprocessing.transcript import participant_text


class TextEncoder:
    """Mockable BERT/ClinicalBERT-style text encoder."""

    def encode(self, turns: list[dict] | None) -> list[float]:
        """Encode participant-only transcript text."""

        text = participant_text(turns or [])
        stress_terms = sum(text.lower().count(term) for term in ["sad", "stress", "trauma", "nightmare", "avoid"])
        length = min(1.0, len(text) / 1000.0)
        return [min(1.0, stress_terms / 5.0), length]

    def predict(self, turns: list[dict] | None) -> BranchOutput:
        """Predict branch-level scores from transcript text."""

        embedding = self.encode(turns)
        score = min(1.0, sum(embedding) / 2.0)
        return BranchOutput.from_scores(score, score * 0.9, embedding)

