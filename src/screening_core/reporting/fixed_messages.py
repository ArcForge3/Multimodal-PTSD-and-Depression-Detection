"""Fixed safety and insufficient-data messages."""

from screening_core.clinical.safety import CRISIS_MESSAGE

INSUFFICIENT_DATA_MESSAGE = "The screening information is incomplete and should be reviewed by a qualified professional."

__all__ = ["CRISIS_MESSAGE", "INSUFFICIENT_DATA_MESSAGE"]

