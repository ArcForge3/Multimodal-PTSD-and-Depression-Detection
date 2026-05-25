"""Device selection helpers."""


def default_device() -> str:
    """Return cuda when available, otherwise cpu."""

    try:
        import torch

        return "cuda" if torch.cuda.is_available() else "cpu"
    except Exception:
        return "cpu"

