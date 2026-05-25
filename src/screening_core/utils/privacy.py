"""Privacy and PHI minimization helpers."""

from __future__ import annotations

import re


def redact_free_text(text: str) -> str:
    """Apply simple email and phone redaction before LLM/report use."""

    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]+", "[redacted-email]", text)
    text = re.sub(r"\b(?:\+?1[-.\s]?)?(?:\(?\d{3}\)?[-.\s]?)\d{3}[-.\s]?\d{4}\b", "[redacted-phone]", text)
    return text

