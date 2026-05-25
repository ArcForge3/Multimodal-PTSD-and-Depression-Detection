"""Video branch encoders."""

from __future__ import annotations

from screening_core.models.base import BranchOutput


class OpenFaceTCNEncoder:
    """MVP TCN-style encoder for OpenFace time-series features."""

    def encode(self, video_path: str | None, features: dict | None = None) -> list[float]:
        """Encode video path and optional OpenFace summary features."""

        base = (len(video_path or "") % 10) / 10.0
        face = float((features or {}).get("face_visible_fraction") or 0.0)
        return [base, face]

    def predict(self, video_path: str | None, features: dict | None = None) -> BranchOutput:
        """Predict branch-level scores from video features."""

        embedding = self.encode(video_path, features)
        score = min(1.0, sum(embedding) / 2.0)
        return BranchOutput.from_scores(score * 0.9, score, embedding)


class OpenFaceBiLSTMEncoder(OpenFaceTCNEncoder):
    """MVP BiLSTM-style encoder with the same smoke behavior."""

