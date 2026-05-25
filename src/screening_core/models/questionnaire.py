"""Questionnaire branch models."""

from __future__ import annotations

from screening_core.clinical.thresholds import clamp_score
from screening_core.models.base import BranchOutput


class QuestionnaireEncoder:
    """Lightweight questionnaire encoder for MVP smoke runs."""

    def encode(self, summary: dict) -> list[float]:
        """Encode questionnaire totals into a compact embedding."""

        dep_total = float(summary.get("phq9_total", summary.get("phq8_total", 0)))
        ptsd_total = float(summary.get("pcl5_total", summary.get("pclc_total", summary.get("pc_ptsd5_total", 0))))
        return [dep_total / 27.0, ptsd_total / 80.0]

    def predict(self, summary: dict) -> BranchOutput:
        """Predict branch-level depression and PTSD probabilities."""

        dep, ptsd = self.encode(summary)
        return BranchOutput.from_scores(clamp_score(dep * 100) / 100.0, clamp_score(ptsd * 100) / 100.0, [dep, ptsd])


class LinearQuestionnaireBaseline(QuestionnaireEncoder):
    """Interpretable linear questionnaire baseline."""

