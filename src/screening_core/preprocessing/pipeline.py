"""Deterministic preprocessing orchestration."""

from __future__ import annotations

from screening_core.preprocessing.asr import MockASRProvider
from screening_core.preprocessing.cache import feature_cache_key
from screening_core.preprocessing.qc import summarize_qc
from screening_core.preprocessing.transcript import filter_participant_turns


def preprocess_session(session: dict, config: dict | None = None, mock: bool = True) -> dict:
    """Preprocess one session into cached, participant-only features."""

    config = config or {"mock": mock}
    transcript = session.get("transcript")
    if transcript is None and session.get("audio_path"):
        transcript = MockASRProvider().transcribe(session["audio_path"])
    transcript = transcript or []
    participant_turns = filter_participant_turns(transcript)
    qc = summarize_qc(participant_turns, session.get("audio_path"), session.get("video_path"))
    cache_key = feature_cache_key([session.get("audio_path"), session.get("video_path")], config)
    return {
        "session_id": session.get("session_id"),
        "transcript": participant_turns,
        "qc": qc,
        "features_hash": cache_key,
    }

