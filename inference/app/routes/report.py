"""Report route helper."""

from inference.app.services.report_service import ReportService


def report_payload(payload) -> dict:
    """Return score plus report response."""

    return ReportService().report(payload)

