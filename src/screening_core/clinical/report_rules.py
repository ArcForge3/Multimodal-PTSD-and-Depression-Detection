"""Guardrail rules for screening reports."""

BANNED_PHRASES = [
    "has ptsd",
    "has depression",
    "diagnosed with",
    "your face proves",
    "your voice proves",
    "employment suitability",
    "fit for work",
]

REQUIRED_PHRASES = [
    "screening",
    "not a diagnosis",
]

