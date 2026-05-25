"""Training-time calibration helpers."""

from __future__ import annotations

from screening_core.models.calibration import TemperatureScaler
from screening_core.utils.io import write_json


def save_temperature(path: str, temperature: float = 1.0) -> dict:
    """Save temperature-scaling parameters."""

    state = TemperatureScaler(temperature).state_dict()
    write_json(path, state)
    return state

