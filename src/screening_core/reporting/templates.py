"""Jinja prompt rendering helpers."""

from __future__ import annotations

from pathlib import Path


def render_template(path: str, **context) -> str:
    """Render a Jinja template, falling back to simple replacement if needed."""

    text = Path(path).read_text(encoding="utf-8")
    try:
        from jinja2 import Template

        return Template(text).render(**context)
    except Exception:
        output = text
        for key, value in context.items():
            output = output.replace("{{ " + key + " }}", str(value))
            output = output.replace("{{" + key + "}}", str(value))
        return output

