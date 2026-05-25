"""Safety rules for acute-risk and human-review handling."""

from __future__ import annotations

import re
from typing import Iterable

from screening_core.schemas import SafetyFlags, TranscriptTurn

CRISIS_MESSAGE = (
    "Your responses include information that should be reviewed by a qualified professional. "
    "If you may be in immediate danger or might harm yourself or someone else, contact local "
    "emergency services now. In the U.S. you can call or text 988 for the Suicide & Crisis Lifeline."
)

SELF_HARM_PATTERNS = [
    r"\bkill myself\b",
    r"\bend my life\b",
    r"\bhurt myself\b",
    r"\bsuicide\b",
    r"\bself[- ]harm\b",
    r"\bcan't stay safe\b",
    r"\bplan to die\b",
]


def detect_self_harm_language(text: str) -> bool:
    """Return true when transcript text contains self-harm or imminent-risk language."""

    lowered = text.lower()
    return any(re.search(pattern, lowered) for pattern in SELF_HARM_PATTERNS)


def transcript_text(turns: Iterable[TranscriptTurn | dict] | None) -> str:
    """Join transcript turns for safety scanning."""

    if not turns:
        return ""
    parts: list[str] = []
    for turn in turns:
        parts.append(str(turn.get("text", "")) if isinstance(turn, dict) else str(turn.text))
    return " ".join(parts)


def evaluate_safety(
    questionnaire_summary: dict,
    transcript_turns: Iterable[TranscriptTurn | dict] | None = None,
    consent_valid: bool = True,
    mandatory_instruments_present: bool = True,
    confidence_low_and_risk_high: bool = False,
) -> SafetyFlags:
    """Evaluate hard-block rules before candidate report generation."""

    suicide_positive = bool(questionnaire_summary.get("suicide_item_positive", False))
    self_harm = detect_self_harm_language(transcript_text(transcript_turns))
    blocked = (
        suicide_positive
        or self_harm
        or not consent_valid
        or not mandatory_instruments_present
        or confidence_low_and_risk_high
    )
    if blocked:
        return SafetyFlags(
            requires_immediate_human_review=True,
            suicide_item_positive=suicide_positive,
            self_harm_language_detected=self_harm,
            report_generation_allowed=False,
            fixed_message_key="crisis_or_human_review",
            fixed_message=CRISIS_MESSAGE,
        )
    return SafetyFlags(
        requires_immediate_human_review=False,
        suicide_item_positive=suicide_positive,
        self_harm_language_detected=self_harm,
        report_generation_allowed=True,
    )

