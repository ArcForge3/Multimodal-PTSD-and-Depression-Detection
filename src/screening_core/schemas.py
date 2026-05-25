"""Runtime schemas for scoring, reporting, and exported artifacts.

The project prefers Pydantic when installed. The lightweight fallback keeps
imports working in bare environments before dependencies are installed.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Literal

try:  # pragma: no cover - covered when pydantic is installed.
    from pydantic import BaseModel, Field
except Exception:  # pragma: no cover - fallback for clean Python images.
    BaseModel = object  # type: ignore

    def Field(default: Any = None, **_: Any) -> Any:
        """Return a plain default when Pydantic is unavailable."""

        return default


def to_dict(obj: Any) -> dict[str, Any]:
    """Convert Pydantic models, dataclasses, or mappings into dictionaries."""

    if hasattr(obj, "model_dump"):
        return obj.model_dump()
    if hasattr(obj, "dict"):
        return obj.dict()
    if hasattr(obj, "__dataclass_fields__"):
        return asdict(obj)
    if isinstance(obj, dict):
        return obj
    return dict(obj)


if BaseModel is not object:

    class PHQ9Payload(BaseModel):
        """PHQ-9 item payload."""

        items: list[int] = Field(default_factory=list)

    class PHQ8Payload(BaseModel):
        """PHQ-8 item payload for public-dataset compatibility."""

        items: list[int] = Field(default_factory=list)

    class PCPtsd5Payload(BaseModel):
        """PC-PTSD-5 item payload."""

        trauma_exposure: bool = False
        items: list[int] = Field(default_factory=list)

    class PCLPayload(BaseModel):
        """PCL-5 or PCL-C item payload."""

        items: list[int] = Field(default_factory=list)

    class QuestionnairePayload(BaseModel):
        """Runtime questionnaire payload."""

        phq9: PHQ9Payload | None = None
        phq8: PHQ8Payload | None = None
        pc_ptsd5: PCPtsd5Payload | None = None
        pcl5: PCLPayload | None = None
        pclc: PCLPayload | None = None

    class MediaPayload(BaseModel):
        """Runtime media path payload."""

        video_path: str | None = None
        audio_path: str | None = None

    class TranscriptTurn(BaseModel):
        """One transcript segment with speaker attribution."""

        speaker: str
        text: str
        start: float | None = None
        end: float | None = None
        confidence: float | None = None

    class RuntimeRequest(BaseModel):
        """Request contract for scoring and reporting."""

        session_id: str
        candidate_id: str
        questionnaires: QuestionnairePayload
        media: MediaPayload | None = None
        transcript: list[TranscriptTurn] | None = None
        metadata: dict[str, Any] = Field(default_factory=dict)

    class RiskScore(BaseModel):
        """Calibrated condition score."""

        score_0_100: float
        risk_band: str
        uncertainty: float

    class DataQuality(BaseModel):
        """Data quality features returned by scoring."""

        audio_snr_db: float | None = None
        asr_confidence: float | None = None
        face_visible_fraction: float | None = None
        missing_modalities: list[str] = Field(default_factory=list)
        quality_warnings: list[str] = Field(default_factory=list)

    class SafetyFlags(BaseModel):
        """Safety state controlling report generation."""

        requires_immediate_human_review: bool = False
        suicide_item_positive: bool = False
        self_harm_language_detected: bool = False
        report_generation_allowed: bool = True
        fixed_message_key: str | None = None
        fixed_message: str | None = None

    class ScreeningOutput(BaseModel):
        """Model output contract for score and report endpoints."""

        session_id: str
        model_version: str
        scores: dict[str, RiskScore]
        questionnaire: dict[str, Any]
        modality_predictions: dict[str, dict[str, Any]]
        data_quality: DataQuality
        safety_flags: SafetyFlags

    class CandidateReport(BaseModel):
        """Candidate-facing report JSON schema."""

        title: str
        screening_notice: str
        what_was_measured: list[str]
        score_summary: dict[str, str]
        symptom_pattern_summary: list[str]
        data_quality_limitations: list[str]
        suggested_next_steps: list[str]
        when_to_seek_help: str
        clinician_review_note: str
        footer_disclaimer: str

    class ReportReview(BaseModel):
        """Guardrail review response."""

        passed: bool
        violations: list[str] = Field(default_factory=list)
        required_edits: list[str] = Field(default_factory=list)

    class ExportedBundleManifest(BaseModel):
        """Metadata for an exported inference bundle."""

        model_version: str
        created_at: str
        artifacts: dict[str, str] = Field(default_factory=dict)

else:

    @dataclass
    class PHQ9Payload:
        """PHQ-9 item payload."""

        items: list[int] = field(default_factory=list)

    @dataclass
    class PHQ8Payload:
        """PHQ-8 item payload for public-dataset compatibility."""

        items: list[int] = field(default_factory=list)

    @dataclass
    class PCPtsd5Payload:
        """PC-PTSD-5 item payload."""

        trauma_exposure: bool = False
        items: list[int] = field(default_factory=list)

    @dataclass
    class PCLPayload:
        """PCL-5 or PCL-C item payload."""

        items: list[int] = field(default_factory=list)

    @dataclass
    class QuestionnairePayload:
        """Runtime questionnaire payload."""

        phq9: PHQ9Payload | None = None
        phq8: PHQ8Payload | None = None
        pc_ptsd5: PCPtsd5Payload | None = None
        pcl5: PCLPayload | None = None
        pclc: PCLPayload | None = None

    @dataclass
    class MediaPayload:
        """Runtime media path payload."""

        video_path: str | None = None
        audio_path: str | None = None

    @dataclass
    class TranscriptTurn:
        """One transcript segment with speaker attribution."""

        speaker: str
        text: str
        start: float | None = None
        end: float | None = None
        confidence: float | None = None

    @dataclass
    class RuntimeRequest:
        """Request contract for scoring and reporting."""

        session_id: str
        candidate_id: str
        questionnaires: QuestionnairePayload
        media: MediaPayload | None = None
        transcript: list[TranscriptTurn] | None = None
        metadata: dict[str, Any] = field(default_factory=dict)

    @dataclass
    class RiskScore:
        """Calibrated condition score."""

        score_0_100: float
        risk_band: str
        uncertainty: float

    @dataclass
    class DataQuality:
        """Data quality features returned by scoring."""

        audio_snr_db: float | None = None
        asr_confidence: float | None = None
        face_visible_fraction: float | None = None
        missing_modalities: list[str] = field(default_factory=list)
        quality_warnings: list[str] = field(default_factory=list)

    @dataclass
    class SafetyFlags:
        """Safety state controlling report generation."""

        requires_immediate_human_review: bool = False
        suicide_item_positive: bool = False
        self_harm_language_detected: bool = False
        report_generation_allowed: bool = True
        fixed_message_key: str | None = None
        fixed_message: str | None = None

    @dataclass
    class ScreeningOutput:
        """Model output contract for score and report endpoints."""

        session_id: str
        model_version: str
        scores: dict[str, RiskScore]
        questionnaire: dict[str, Any]
        modality_predictions: dict[str, dict[str, Any]]
        data_quality: DataQuality
        safety_flags: SafetyFlags

    @dataclass
    class CandidateReport:
        """Candidate-facing report JSON schema."""

        title: str
        screening_notice: str
        what_was_measured: list[str]
        score_summary: dict[str, str]
        symptom_pattern_summary: list[str]
        data_quality_limitations: list[str]
        suggested_next_steps: list[str]
        when_to_seek_help: str
        clinician_review_note: str
        footer_disclaimer: str

    @dataclass
    class ReportReview:
        """Guardrail review response."""

        passed: bool
        violations: list[str] = field(default_factory=list)
        required_edits: list[str] = field(default_factory=list)

    @dataclass
    class ExportedBundleManifest:
        """Metadata for an exported inference bundle."""

        model_version: str
        created_at: str
        artifacts: dict[str, str] = field(default_factory=dict)

