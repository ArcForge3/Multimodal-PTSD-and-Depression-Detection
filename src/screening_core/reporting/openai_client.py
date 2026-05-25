"""OpenAI Responses API report client with no-network mock mode."""

from __future__ import annotations

import json
import os


class OpenAIReportClient:
    """Report client using OpenAI Responses API or a deterministic mock."""

    def __init__(self, model: str | None = None, api_key: str | None = None, mock_mode: bool | None = None) -> None:
        """Initialize the client."""

        self.model = model or os.getenv("OPENAI_REPORT_MODEL", "gpt-5.5")
        self.mock_mode = os.getenv("LLM_MOCK_MODE", "true").lower() == "true" if mock_mode is None else mock_mode
        self.client = None
        if not self.mock_mode:
            from openai import OpenAI

            self.client = OpenAI(api_key=api_key)

    def generate_report(self, payload: dict, system_prompt: str | None = None, user_prompt: str | None = None, json_schema: dict | None = None) -> dict:
        """Generate a report, returning JSON that matches the public schema."""

        if self.mock_mode:
            return _mock_report(payload)
        response = self.client.responses.create(
            model=self.model,
            input=[
                {"role": "system", "content": system_prompt or ""},
                {"role": "user", "content": user_prompt or json.dumps(payload)},
            ],
            temperature=0.2,
            store=False,
            text={
                "format": {
                    "type": "json_schema",
                    "name": "candidate_screening_report",
                    "schema": json_schema or {"type": "object"},
                    "strict": True,
                }
            },
        )
        text = getattr(response, "output_text", "{}")
        return json.loads(text)

    def review_report(self, payload: dict, report: dict) -> dict:
        """Review a report using local guardrail rules in mock mode."""

        from screening_core.reporting.guardrails import review_report_text

        return review_report_text(json.dumps(report))


def _mock_report(payload: dict) -> dict:
    """Build a deterministic report from structured screening payload."""

    scores = payload.get("scores", {})
    dep = scores.get("depression", {}).get("risk_band", "unknown")
    ptsd = scores.get("ptsd", {}).get("risk_band", "unknown")
    return {
        "title": "Your Screening Summary",
        "screening_notice": "This is a screening summary, not a diagnosis.",
        "what_was_measured": ["Questionnaire responses", "Participant-only transcript and available media quality signals"],
        "score_summary": {
            "depression": f"Depression screening risk band: {dep}.",
            "ptsd": f"PTSD screening risk band: {ptsd}.",
        },
        "symptom_pattern_summary": ["The summary reflects structured screening outputs and available modality signals."],
        "data_quality_limitations": payload.get("data_quality", {}).get("quality_warnings", []),
        "suggested_next_steps": ["Consider discussing these results with a qualified clinician."],
        "when_to_seek_help": "If you may be in immediate danger or might harm yourself or someone else, contact local emergency services now. In the U.S. you can call or text 988.",
        "clinician_review_note": "A qualified professional should interpret these screening results in context.",
        "footer_disclaimer": "This screening report is not a diagnosis and should not be used for employment decisions.",
    }

