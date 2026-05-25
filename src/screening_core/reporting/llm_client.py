"""LLM provider protocol."""

from __future__ import annotations

from typing import Protocol


class ReportLLMClient(Protocol):
    """Provider interface for candidate report generation and review."""

    def generate_report(self, payload: dict, system_prompt: str | None = None, user_prompt: str | None = None, json_schema: dict | None = None) -> dict:
        """Generate a candidate-facing report."""

    def review_report(self, payload: dict, report: dict) -> dict:
        """Review a generated report against safety rules."""

