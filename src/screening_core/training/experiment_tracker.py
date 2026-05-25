"""Experiment tracking abstraction."""


class NoOpExperimentTracker:
    """No-op tracker matching MLflow/W&B style calls."""

    def log_metric(self, name: str, value: float) -> None:
        """Ignore a metric."""

    def log_artifact(self, path: str) -> None:
        """Ignore an artifact."""

