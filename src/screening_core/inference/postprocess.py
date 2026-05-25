"""Inference postprocessing helpers."""

from screening_core.clinical.thresholds import risk_band
from screening_core.schemas import RiskScore


def make_risk_score(score: float, uncertainty: float, urgent: bool = False) -> RiskScore:
    """Build a calibrated risk score object."""

    return RiskScore(score_0_100=score, risk_band=risk_band(score, urgent), uncertainty=uncertainty)

