"""Custom exceptions for predictable application failures."""


class ScreeningError(Exception):
    """Base exception for screening workflow errors."""


class ValidationError(ScreeningError):
    """Raised when user-provided data violates a contract."""


class SafetyGateError(ScreeningError):
    """Raised when an unsafe report-generation path is attempted."""

