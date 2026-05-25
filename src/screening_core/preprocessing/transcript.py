"""Transcript filtering and prompt-leakage removal."""

from __future__ import annotations

INTERVIEWER_SPEAKERS = {"interviewer", "ellie", "agent", "system", "clinician"}
PARTICIPANT_SPEAKERS = {"participant", "candidate", "patient", "user", "subject"}


def filter_participant_turns(turns: list[dict], participant_speakers: set[str] | None = None) -> list[dict]:
    """Keep participant-only turns and remove interviewer/system prompts."""

    allowed = {speaker.lower() for speaker in (participant_speakers or PARTICIPANT_SPEAKERS)}
    output: list[dict] = []
    for turn in turns:
        speaker = str(turn.get("speaker", "")).strip().lower()
        if speaker in allowed and speaker not in INTERVIEWER_SPEAKERS:
            output.append(turn)
    return output


def participant_text(turns: list[dict]) -> str:
    """Join participant text for text modeling and safety scans."""

    return " ".join(str(turn.get("text", "")).strip() for turn in filter_participant_turns(turns)).strip()

