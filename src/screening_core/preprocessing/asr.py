"""ASR provider abstractions and mock/OpenAI placeholders."""

from __future__ import annotations

import os
from typing import Protocol


class ASRProvider(Protocol):
    """Protocol for speech-to-text providers."""

    def transcribe(self, audio_path: str) -> list[dict]:
        """Transcribe audio into speaker-attributed turns."""


class MockASRProvider:
    """No-network ASR provider for tests and smoke runs."""

    def transcribe(self, audio_path: str) -> list[dict]:
        """Return a deterministic participant transcript."""

        return [{"speaker": "participant", "text": "I have had some stress but I can stay safe.", "confidence": 0.91}]


class OpenAIASRProvider:
    """OpenAI transcription provider using the configured diarized model."""

    def __init__(self, model: str | None = None, mock_mode: bool = True) -> None:
        """Initialize the ASR provider."""

        self.model = model or os.getenv("OPENAI_ASR_MODEL", "gpt-4o-transcribe-diarize")
        self.mock_mode = mock_mode
        self.client = None
        if not mock_mode:
            from openai import OpenAI

            self.client = OpenAI()

    def transcribe(self, audio_path: str) -> list[dict]:
        """Transcribe audio with speaker-aware JSON when not mocked."""

        if self.mock_mode:
            return MockASRProvider().transcribe(audio_path)
        with open(audio_path, "rb") as audio_file:
            response = self.client.audio.transcriptions.create(
                model=self.model,
                file=audio_file,
                response_format="diarized_json",
                chunking_strategy="auto",
            )
        return getattr(response, "segments", [])

