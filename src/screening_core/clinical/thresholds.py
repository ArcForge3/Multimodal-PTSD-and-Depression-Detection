"""Configurable screening threshold helpers."""

from __future__ import annotations

from screening_core.constants import RISK_ELEVATED, RISK_LOW, RISK_MODERATE, RISK_URGENT


def risk_band(score_0_100: float, urgent: bool = False) -> str:
    """Map a 0-100 risk score to a screening band."""

    if urgent:
        return RISK_URGENT
    if score_0_100 < 30:
        return RISK_LOW
    if score_0_100 < 60:
        return RISK_MODERATE
    return RISK_ELEVATED


def clamp_score(score: float) -> float:
    """Clamp a score into [0, 100]."""

    return max(0.0, min(100.0, float(score)))

