"""Shared multitask heads."""


def multitask_head_from_embedding(embedding: list[float]) -> dict[str, float]:
    """Create deterministic multitask outputs from a small embedding."""

    mean_value = sum(embedding) / max(1, len(embedding))
    return {
        "depression_logit": mean_value,
        "ptsd_logit": mean_value * 0.9,
        "depression_severity": mean_value * 27.0,
        "ptsd_severity": mean_value * 80.0,
    }

