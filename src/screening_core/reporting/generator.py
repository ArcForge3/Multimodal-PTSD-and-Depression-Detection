"""Candidate report generation orchestration."""

from __future__ import annotations

from screening_core.schemas import to_dict
from screening_core.reporting.openai_client import OpenAIReportClient


def generate_candidate_report(screening_output, client: OpenAIReportClient | None = None) -> dict:
    """Generate or block a candidate report based on safety flags."""

    payload = to_dict(screening_output)
    safety = payload.get("safety_flags", {})
    if not safety.get("report_generation_allowed", True):
        return {
            "report_generation_allowed": False,
            "requires_immediate_human_review": True,
            "fixed_message_key": safety.get("fixed_message_key"),
            "fixed_message": safety.get("fixed_message"),
        }
    client = client or OpenAIReportClient(mock_mode=True)
    report = client.generate_report(payload)
    review = client.review_report(payload, report)
    return {"report_generation_allowed": True, "report": report, "review": review}

