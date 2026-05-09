# app/tts.py

from TTS.api import TTS
import os

# Load XTTS model only once (outside function for efficiency)
tts = TTS(model_name="tts_models/multilingual/multi-dataset/xtts_v2", progress_bar=False, gpu=False)

def generate_speech(text: str, language: str = "en", output_path: str = "outputs/localized_audio.wav") -> str:
    """Generate speech using XTTS with random speaker."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    tts.tts_to_file(text=text, speaker="random", language=language, file_path=output_path)
    return output_path

