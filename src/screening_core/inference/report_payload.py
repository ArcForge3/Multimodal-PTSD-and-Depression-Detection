"""Report payload construction."""

from __future__ import annotations

from screening_core.schemas import to_dict


def build_report_payload(screening_output) -> dict:
    """Build minimized structured payload for report generation."""

    payload = to_dict(screening_output)
    payload.pop("candidate_id", None)
    return payload

