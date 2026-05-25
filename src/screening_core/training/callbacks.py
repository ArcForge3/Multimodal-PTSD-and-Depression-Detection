"""Training callbacks."""


class EarlyStopping:
    """Minimal early-stopping state container."""

    def __init__(self, patience: int = 3) -> None:
        """Initialize with patience."""

        self.patience = patience
        self.best: float | None = None
        self.bad_epochs = 0

    def should_stop(self, metric: float) -> bool:
        """Update state and return whether training should stop."""

        if self.best is None or metric > self.best:
            self.best = metric
            self.bad_epochs = 0
            return False
        self.bad_epochs += 1
        return self.bad_epochs >= self.patience

