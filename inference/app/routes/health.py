"""Health route helpers."""

from screening_core.version import MODEL_VERSION, __version__


def health_payload() -> dict:
    """Return service health."""

    return {"status": "ok"}


def version_payload() -> dict:
    """Return package and model versions."""

    return {"package_version": __version__, "model_version": MODEL_VERSION}

