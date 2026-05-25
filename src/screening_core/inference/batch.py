"""Batch inference helpers."""

from __future__ import annotations

from screening_core.inference.predictor import ScreeningPredictor
from screening_core.schemas import MediaPayload, PCPtsd5Payload, PHQ9Payload, PCLPayload, QuestionnairePayload, RuntimeRequest, to_dict


def demo_request() -> RuntimeRequest:
    """Create a safe demo request for smoke inference."""

    return RuntimeRequest(
        session_id="demo-session-001",
        candidate_id="hashed-or-pseudonymous-id",
        questionnaires=QuestionnairePayload(
            phq9=PHQ9Payload(items=[0, 1, 2, 0, 1, 1, 0, 0, 0]),
            pc_ptsd5=PCPtsd5Payload(trauma_exposure=True, items=[1, 0, 1, 0, 1]),
            pcl5=PCLPayload(items=[0, 1, 2, 3, 0, 1, 0, 2, 1, 0, 0, 1, 1, 0, 0, 1, 2, 1, 0, 0]),
        ),
        media=MediaPayload(video_path="/mock/runtime/session.mp4", audio_path="/mock/runtime/session.wav"),
        transcript=[{"speaker": "participant", "text": "I have felt stressed and tired but I can stay safe.", "confidence": 0.91}],
        metadata={"language": "en", "consent_version": "v1.0", "timezone": "America/Los_Angeles"},
    )


def run_demo_batch() -> dict:
    """Run the demo request through the predictor."""

    return to_dict(ScreeningPredictor().predict(demo_request()))

