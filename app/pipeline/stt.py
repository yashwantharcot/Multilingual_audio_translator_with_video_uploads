# stt.py
import whisper

class SpeechToText:
    def __init__(self, model_size="tiny"):
        self.model = whisper.load_model(model_size)

    def transcribe(self, audio_path: str) -> str:
        result = self.model.transcribe(audio_path)
        return result['text']
