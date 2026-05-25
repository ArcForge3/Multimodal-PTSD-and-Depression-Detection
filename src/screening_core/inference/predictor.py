"""Shared screening predictor for CLI and API paths."""

from __future__ import annotations

from screening_core.clinical.instruments import normalize_questionnaires
from screening_core.clinical.safety import evaluate_safety
from screening_core.inference.postprocess import make_risk_score
from screening_core.models.audio_encoder import AudioEncoder
from screening_core.models.fusion import LateFusionMLP
from screening_core.models.questionnaire import QuestionnaireEncoder
from screening_core.models.text_encoder import TextEncoder
from screening_core.models.video_encoder import OpenFaceTCNEncoder
from screening_core.preprocessing.qc import summarize_qc
from screening_core.schemas import DataQuality, ScreeningOutput
from screening_core.version import MODEL_VERSION


class ScreeningPredictor:
    """Runnable MVP predictor using questionnaire, text, audio, video, and late fusion."""

    def __init__(self, model_version: str = MODEL_VERSION) -> None:
        """Initialize branch encoders and fusion model."""

        self.model_version = model_version
        self.questionnaire = QuestionnaireEncoder()
        self.text = TextEncoder()
        self.audio = AudioEncoder()
        self.video = OpenFaceTCNEncoder()
        self.fusion = LateFusionMLP()

    def predict(self, request) -> ScreeningOutput:
        """Score one runtime request and return the public output contract."""

        questionnaires = _get(request, "questionnaires", {})
        transcript = _get(request, "transcript", None) or []
        media = _get(request, "media", None)
        metadata = _get(request, "metadata", {}) or {}
        questionnaire_summary = normalize_questionnaires(questionnaires)
        media_dict = _asdict(media) if media else {}
        qc_dict = summarize_qc(transcript, media_dict.get("audio_path"), media_dict.get("video_path"))

        q = self.questionnaire.predict(questionnaire_summary)
        t = self.text.predict(transcript)
        a = self.audio.predict(media_dict.get("audio_path"))
        v = self.video.predict(media_dict.get("video_path"), {"face_visible_fraction": qc_dict.get("face_visible_fraction") or 0.0})
        modality_predictions = {
            "questionnaire": {"depression": q["depression"], "ptsd": q["ptsd"], "available": bool(questionnaire_summary), "uncertainty": q["uncertainty"]},
            "text": {"depression": t["depression"], "ptsd": t["ptsd"], "available": bool(transcript), "uncertainty": t["uncertainty"]},
            "audio": {"depression": a["depression"], "ptsd": a["ptsd"], "available": bool(media_dict.get("audio_path")), "uncertainty": a["uncertainty"]},
            "video": {"depression": v["depression"], "ptsd": v["ptsd"], "available": bool(media_dict.get("video_path")), "uncertainty": v["uncertainty"]},
        }
        fusion = self.fusion.predict(modality_predictions, qc_dict)
        mandatory_present = bool(questionnaire_summary.get("phq9_total") is not None or questionnaire_summary.get("phq8_total") is not None)
        mandatory_present = mandatory_present and bool(
            questionnaire_summary.get("pcl5_total") is not None
            or questionnaire_summary.get("pclc_total") is not None
            or questionnaire_summary.get("pc_ptsd5_total") is not None
        )
        consent_valid = bool(metadata.get("consent_version", ""))
        safety = evaluate_safety(questionnaire_summary, transcript, consent_valid, mandatory_present)
        urgent = bool(safety.requires_immediate_human_review)
        return ScreeningOutput(
            session_id=_get(request, "session_id", "unknown-session"),
            model_version=self.model_version,
            scores={
                "depression": make_risk_score(fusion["depression"], fusion["uncertainty"], urgent),
                "ptsd": make_risk_score(fusion["ptsd"], fusion["uncertainty"], urgent),
            },
            questionnaire=questionnaire_summary,
            modality_predictions=modality_predictions,
            data_quality=DataQuality(**qc_dict),
            safety_flags=safety,
        )


def _get(obj, key: str, default=None):
    """Get an attribute or dict key."""

    return obj.get(key, default) if isinstance(obj, dict) else getattr(obj, key, default)


def _asdict(obj) -> dict:
    """Return dict-like media payload."""

    if isinstance(obj, dict):
        return obj
    if hasattr(obj, "model_dump"):
        return obj.model_dump()
    if hasattr(obj, "__dict__"):
        return obj.__dict__
    return {}

