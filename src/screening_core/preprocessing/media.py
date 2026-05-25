"""Media extraction wrappers."""


def extract_audio_from_video(video_path: str, output_path: str, ffmpeg_bin: str = "ffmpeg", mock: bool = True) -> str:
    """Extract 16 kHz mono audio from video or return the planned output in mock mode."""

    if mock:
        return output_path
    raise NotImplementedError(f"External ffmpeg execution not enabled: {ffmpeg_bin} {video_path}")

