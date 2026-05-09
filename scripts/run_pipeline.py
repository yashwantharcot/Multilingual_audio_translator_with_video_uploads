# scripts/run_pipeline.py
from app.pipeline.translator import Translator

translator = Translator(src_lang="en", tgt_lang="hi")
translated = translator.translate("India is a diverse country.")
print(translated)
# scripts/run_pipeline.py (continued)
from app.pipeline.tts import TTSGenerator

tts = TTSGenerator()
tts.speak(translated, "outputs/hindi_audio.wav")
# run_pipeline.py
from app.pipeline.translator import Translator
from app.pipeline.transliterator import Transliterator
from app.pipeline.tts import TTSGenerator
from app.pipeline.stt import SpeechToText
from app.pipeline.video import overlay_audio_on_video, add_subtitles_to_video
from app.pipeline.metrics import measure_latency, memory_usage

@measure_latency
def full_pipeline_demo():
    # Step 1: Transcribe audio (optional)
    stt = SpeechToText()
    print("\n📢 Transcribing speech...")
    input_text = stt.transcribe("demo_assets/sample_audio_hi.wav")
    print(f"📝 Transcribed Text: {input_text}")

    # Step 2: Translate text (hi → en → ta as example)
    translator = Translator(src_lang="hi", tgt_lang="en")
    translated_en = translator.translate(input_text)
    print(f"🌐 Translated to English: {translated_en}")

    translator = Translator(src_lang="en", tgt_lang="ta")
    translated_ta = translator.translate(translated_en)
    print(f"🌐 Translated to Tamil: {translated_ta}")

    # Step 3: Transliterate (optional phonetic tone)
    transliterator = Transliterator()
    transliterated = transliterator.transliterate_text(translated_ta, "ta")
    print(f"🔤 Transliterated (Tamil Script): {transliterated}")

    # Step 4: Text-to-Speech
    tts = TTSGenerator()
    audio_path = tts.speak(translated_ta, output_path="outputs/tts_tamil.wav")
    print(f"🔊 TTS Audio saved at: {audio_path}")

    # Step 5: Add voice to video
    overlay_audio_on_video("demo_assets/pib_video_clip.mp4", audio_path, "outputs/tamil_dubbed.mp4")
    print("🎬 Tamil voice-over added to video.")

    # Step 6: Add subtitle
    add_subtitles_to_video("demo_assets/pib_video_clip.mp4", translated_ta, "outputs/tamil_subtitled.mp4")
    print("📝 Tamil subtitle added to video.")

    # Step 7: Show memory
    memory_usage()

if __name__ == "__main__":
    full_pipeline_demo()
