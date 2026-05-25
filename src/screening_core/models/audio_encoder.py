"""Audio branch encoder."""

from __future__ import annotations

from screening_core.models.base import BranchOutput


class AudioEncoder:
    """Mockable wav2vec2/WavLM-style audio encoder."""

    def encode(self, audio_path: str | None, egemaps: dict | None = None) -> list[float]:
        """Encode audio path and optional eGeMAPS features."""

        base = (len(audio_path or "") % 10) / 10.0
        egemaps_value = float((egemaps or {}).get("egemaps_mean", 0.0))
        return [base, egemaps_value]

    def predict(self, audio_path: str | None, egemaps: dict | None = None) -> BranchOutput:
        """Predict branch-level scores from audio features."""

        embedding = self.encode(audio_path, egemaps)
        score = min(1.0, sum(embedding) / 2.0)
        return BranchOutput.from_scores(score, score * 0.95, embedding)

