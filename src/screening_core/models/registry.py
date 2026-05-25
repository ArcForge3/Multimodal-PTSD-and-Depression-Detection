"""Model registry."""

from screening_core.models.audio_encoder import AudioEncoder
from screening_core.models.fusion import LateFusionMLP
from screening_core.models.questionnaire import QuestionnaireEncoder
from screening_core.models.text_encoder import TextEncoder
from screening_core.models.video_encoder import OpenFaceTCNEncoder

MODEL_REGISTRY = {
    "questionnaire": QuestionnaireEncoder,
    "text": TextEncoder,
    "audio": AudioEncoder,
    "video": OpenFaceTCNEncoder,
    "fusion": LateFusionMLP,
}

