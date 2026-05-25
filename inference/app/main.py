"""FastAPI app for screening inference."""

from __future__ import annotations

from screening_core.inference.batch import demo_request
from screening_core.preprocessing.pipeline import preprocess_session
from screening_core.schemas import RuntimeRequest
from screening_core.version import MODEL_VERSION, __version__

try:
    from fastapi import FastAPI
except Exception:  # pragma: no cover - used before dependencies are installed.
    FastAPI = None  # type: ignore


if FastAPI is not None:
    app = FastAPI(title="PTSD/Depression Screening MVP", version=__version__)

    @app.get("/health")
    def health() -> dict:
        """Return service health."""

        return {"status": "ok"}

    @app.get("/version")
    def version() -> dict:
        """Return package and model versions."""

        return {"package_version": __version__, "model_version": MODEL_VERSION}

    @app.post("/v1/score")
    def score(payload: RuntimeRequest) -> dict:
        """Score a runtime request without generating a report."""

        from inference.app.services.scoring_service import ScoringService

        return ScoringService().score(payload)

    @app.post("/v1/report")
    def report(payload: RuntimeRequest) -> dict:
        """Score a request and generate or block the report."""

        from inference.app.services.report_service import ReportService

        return ReportService().report(payload)

    @app.post("/v1/preprocess")
    def preprocess(payload: dict) -> dict:
        """Run immediate mocked preprocessing."""

        return preprocess_session(payload)
else:

    class _FallbackApp:
        """Tiny app placeholder when FastAPI is not installed."""

        def __init__(self) -> None:
            """Initialize fallback routes."""

            self.routes = []

    app = _FallbackApp()


def main() -> None:
    """Print a demo response when run without uvicorn."""

    from screening_core.inference.predictor import ScreeningPredictor
    from screening_core.schemas import to_dict

    print(to_dict(ScreeningPredictor().predict(demo_request())))


if __name__ == "__main__":
    main()

