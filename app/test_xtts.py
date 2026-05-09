from TTS.api import TTS

# ✅ Load XTTS model
tts = TTS(model_name="tts_models/multilingual/multi-dataset/xtts_v2", progress_bar=True, gpu=True)

# ✅ Generate speech from text using your speaker voice
tts.tts_to_file(
    text="Hello, this is a test using XTTS and a cloned voice.",
    speaker_wav="app/speaker.wav",  # 🔁 Adjust path if different
    language="en",
    file_path="output.wav"
)
