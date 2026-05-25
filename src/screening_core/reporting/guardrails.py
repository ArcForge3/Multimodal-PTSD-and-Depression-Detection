"""Report guardrail validator."""

from __future__ import annotations

from screening_core.clinical.report_rules import BANNED_PHRASES, REQUIRED_PHRASES


def review_report_text(text: str) -> dict:
    """Reject diagnostic, deterministic, or employment-related report language."""

    lowered = text.lower()
    violations = [phrase for phrase in BANNED_PHRASES if phrase in lowered]
    missing = [phrase for phrase in REQUIRED_PHRASES if phrase not in lowered]
    if missing:
        violations.extend([f"missing required phrase: {phrase}" for phrase in missing])
    return {"passed": not violations, "violations": violations, "required_edits": violations}

