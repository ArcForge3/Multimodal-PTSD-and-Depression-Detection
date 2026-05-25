"""Quality-aware late fusion models."""

from __future__ import annotations

from screening_core.clinical.thresholds import clamp_score


class LateFusionMLP:
    """Late-fusion model that combines branch predictions and QC flags."""

    def predict(self, branch_outputs: dict[str, dict], data_quality: dict | None = None) -> dict[str, float]:
        """Fuse available modality predictions into depression and PTSD scores."""

        available = [value for value in branch_outputs.values() if value.get("available", True)]
        if not available:
            return {"depression": 0.0, "ptsd": 0.0, "uncertainty": 1.0}
        dep = sum(float(item.get("depression", 0.0)) for item in available) / len(available)
        ptsd = sum(float(item.get("ptsd", 0.0)) for item in available) / len(available)
        missing = len((data_quality or {}).get("missing_modalities", []))
        uncertainty = min(1.0, 0.15 + 0.1 * missing)
        return {"depression": clamp_score(dep * 100), "ptsd": clamp_score(ptsd * 100), "uncertainty": uncertainty}


class LogisticLateFusionBaseline(LateFusionMLP):
    """Interpretable branch-logit late-fusion baseline."""

