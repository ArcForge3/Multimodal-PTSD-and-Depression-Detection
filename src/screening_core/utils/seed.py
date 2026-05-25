"""Reproducibility helper."""

from __future__ import annotations

import random


def set_seed(seed: int) -> None:
    """Seed standard Python and optional numerical libraries."""

    random.seed(seed)
    try:
        import numpy as np

        np.random.seed(seed)
    except Exception:
        pass
    try:
        import torch

        torch.manual_seed(seed)
    except Exception:
        pass

