"""Audit log middleware placeholder."""


def audit_event(event: str, payload: dict | None = None) -> dict:
    """Return structured audit event metadata without storing PHI."""

    return {"event": event, "keys": sorted((payload or {}).keys())}

