"""Validated-instrument scoring helpers.

These functions preserve original questionnaire totals and cluster scores so
the screening output remains interpretable and auditable.
"""

from __future__ import annotations

from typing import Iterable

from screening_core.exceptions import ValidationError


def _validate_items(items: Iterable[int], expected: int, lo: int, hi: int, name: str) -> list[int]:
    """Validate item count and item range."""

    values = [int(item) for item in items]
    if len(values) != expected:
        raise ValidationError(f"{name} requires {expected} items, got {len(values)}")
    if any(item < lo or item > hi for item in values):
        raise ValidationError(f"{name} items must be in [{lo}, {hi}]")
    return values


def score_phq9(items: Iterable[int]) -> dict[str, int | str | bool]:
    """Score PHQ-9 and return total, severity band, and item-9 flag."""

    values = _validate_items(items, 9, 0, 3, "PHQ-9")
    total = sum(values)
    return {"phq9_total": total, "depression_severity": phq_band(total), "suicide_item_positive": values[8] > 0}


def score_phq8(items: Iterable[int]) -> dict[str, int | str]:
    """Score PHQ-8 for public-dataset compatibility."""

    values = _validate_items(items, 8, 0, 3, "PHQ-8")
    total = sum(values)
    return {"phq8_total": total, "depression_severity": phq_band(total)}


def phq_band(total: int) -> str:
    """Map PHQ total to a commonly used severity band."""

    if total <= 4:
        return "minimal"
    if total <= 9:
        return "mild"
    if total <= 14:
        return "moderate"
    if total <= 19:
        return "moderately severe"
    return "severe"


def score_pc_ptsd5(trauma_exposure: bool, items: Iterable[int]) -> dict[str, int | bool]:
    """Score PC-PTSD-5, preserving the trauma-exposure gate."""

    values = _validate_items(items, 5, 0, 1, "PC-PTSD-5")
    total = sum(values) if trauma_exposure else 0
    return {"pc_ptsd5_total": total, "pc_ptsd5_positive": trauma_exposure and total >= 3}


def score_pcl5(items: Iterable[int]) -> dict[str, int | str | dict[str, int]]:
    """Score PCL-5 total and DSM-5 symptom clusters."""

    values = _validate_items(items, 20, 0, 4, "PCL-5")
    clusters = {
        "ptsd_reexperiencing": sum(values[0:5]),
        "ptsd_avoidance": sum(values[5:7]),
        "ptsd_negative_mood_cognition": sum(values[7:14]),
        "ptsd_arousal_reactivity": sum(values[14:20]),
    }
    total = sum(values)
    return {"pcl5_total": total, "ptsd_severity": pcl_band(total), "cluster_scores": clusters}


def score_pclc(items: Iterable[int]) -> dict[str, int | str]:
    """Score PCL-C compatibility labels used by older public datasets."""

    values = _validate_items(items, 17, 1, 5, "PCL-C")
    total = sum(values)
    return {"pclc_total": total, "ptsd_severity": pcl_band(total)}


def pcl_band(total: int) -> str:
    """Map PCL-style total to a broad screening severity band."""

    if total < 20:
        return "low"
    if total < 33:
        return "moderate"
    if total < 50:
        return "elevated"
    return "high"


def normalize_questionnaires(questionnaires) -> dict:
    """Score any supplied supported questionnaires into one summary dictionary."""

    result: dict = {}
    phq9 = getattr(questionnaires, "phq9", None) if not isinstance(questionnaires, dict) else questionnaires.get("phq9")
    phq8 = getattr(questionnaires, "phq8", None) if not isinstance(questionnaires, dict) else questionnaires.get("phq8")
    pc = getattr(questionnaires, "pc_ptsd5", None) if not isinstance(questionnaires, dict) else questionnaires.get("pc_ptsd5")
    pcl5 = getattr(questionnaires, "pcl5", None) if not isinstance(questionnaires, dict) else questionnaires.get("pcl5")
    pclc = getattr(questionnaires, "pclc", None) if not isinstance(questionnaires, dict) else questionnaires.get("pclc")

    if phq9:
        result.update(score_phq9(_items(phq9)))
    elif phq8:
        result.update(score_phq8(_items(phq8)))
    if pc:
        exposure = bool(pc.get("trauma_exposure", False)) if isinstance(pc, dict) else bool(pc.trauma_exposure)
        result.update(score_pc_ptsd5(exposure, _items(pc)))
    if pcl5:
        result.update(score_pcl5(_items(pcl5)))
    elif pclc:
        result.update(score_pclc(_items(pclc)))
    return result


def _items(payload) -> list[int]:
    """Extract an item vector from dicts or objects."""

    return list(payload.get("items", [])) if isinstance(payload, dict) else list(payload.items)

