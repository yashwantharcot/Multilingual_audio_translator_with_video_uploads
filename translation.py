import os
import tempfile
import whisper
from gtts import gTTS
from moviepy.editor import VideoFileClip, AudioFileClip
from deep_translator import GoogleTranslator
import gradio as gr

# 🌍 Language code map
LANGUAGES = {
    "English": "en", "Hindi": "hi", "Telugu": "te", "Tamil": "ta",
    "Bengali": "bn", "Kannada": "kn", "Gujarati": "gu", "Marathi": "mr",
    "Punjabi": "pa", "Urdu": "ur", "Malayalam": "ml", "Odia": "or"
}

# === Utility Functions ===

def extract_audio(video_path, audio_path="temp_audio.wav"):
    video = VideoFileClip(video_path)
    video.audio.write_audiofile(audio_path)
    return audio_path

def transcribe_audio(audio_path):
    model = whisper.load_model("base")  # or "small", "medium"
    result = model.transcribe(audio_path)
    return result["text"]

def translate_text(text, target_lang):
    try:
        return GoogleTranslator(source='auto', target=target_lang).translate(text)
    except Exception as e:
        print(f"[Translation Error] {e}")
        return "Translation failed."

def generate_tts(text, lang_code, output_path="translated_audio.mp3"):
    try:
        tts = gTTS(text=text, lang=lang_code)
        tts.save(output_path)
        return output_path
    except Exception as e:
        print(f"[gTTS Error] {e}")
        return ""

def merge_audio_with_video(video_path, audio_path, output_path="translated_video.mp4"):
    video = VideoFileClip(video_path)
    new_audio = AudioFileClip(audio_path)
    final = video.set_audio(new_audio)
    final.write_videofile(output_path, codec='libx264', audio_codec='aac')
    return output_path

# === Video Translation Function ===
def translate_video(video_path, target_language):
    lang_code = LANGUAGES[target_language]
    audio_path = extract_audio(video_path)
    original_text = transcribe_audio(audio_path)
    translated_text = translate_text(original_text, lang_code)
    tts_path = generate_tts(translated_text, lang_code)
    output_video = merge_audio_with_video(video_path, tts_path)
    return output_video

# === Text Translation with Voice ===
def handle_text_translation(input_text, target_language):
    lang_code = LANGUAGES.get(target_language, "en")
    translated = translate_text(input_text.strip(), lang_code)
    tts_path = generate_tts(translated, lang_code)
    return translated, tts_path if os.path.exists(tts_path) else None

# === Gradio Tabs ===

with gr.Blocks(title="🧠 BHASHASETU MULTILINGUAL AI TRANSLATOR") as demo:
    gr.Markdown("## 🌐 **BHASHASETU: Translate Video & Text with Voice in Indian Languages**")

    with gr.Tabs():
        with gr.Tab("🎬 Video Translator"):
            with gr.Row():
                video_input = gr.Video(label="Upload a Video")
                language_dropdown = gr.Dropdown(choices=list(LANGUAGES.keys()), label="Select Target Language")
            translated_video = gr.Video(label="Translated Video Output")
            video_translate_button = gr.Button("Translate Video")

            video_translate_button.click(
                translate_video,
                inputs=[video_input, language_dropdown],
                outputs=[translated_video]
            )

        with gr.Tab("📝 Text Translator + 🗣️ Voice"):
            with gr.Row():
                text_input = gr.Textbox(label="Enter Text in Any Language")
                text_lang_dropdown = gr.Dropdown(choices=list(LANGUAGES.keys()), label="Translate to")
            translated_output = gr.Textbox(label="Translated Text")
            audio_output = gr.Audio(label="Voice Output")
            text_translate_button = gr.Button("Translate Text & Generate Voice")

            text_translate_button.click(
                handle_text_translation,
                inputs=[text_input, text_lang_dropdown],
                outputs=[translated_output, audio_output]
            )

# === Launch ===
if __name__ == "__main__":
    demo.launch()