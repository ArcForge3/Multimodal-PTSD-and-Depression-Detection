"""Calibration utilities."""

from __future__ import annotations

import math


class TemperatureScaler:
    """Simple temperature scaling for classification logits."""

    def __init__(self, temperature: float = 1.0) -> None:
        """Initialize a scaler with positive temperature."""

        self.temperature = max(1e-6, float(temperature))

    def calibrate_logit(self, logit: float) -> float:
        """Apply temperature and return calibrated probability."""

        scaled = float(logit) / self.temperature
        return 1.0 / (1.0 + math.exp(-scaled))

    def state_dict(self) -> dict[str, float]:
        """Return serializable calibration state."""

        return {"temperature": self.temperature}

    @classmethod
    def from_state_dict(cls, state: dict[str, float]) -> "TemperatureScaler":
        """Restore a scaler from serialized state."""

        return cls(state.get("temperature", 1.0))

