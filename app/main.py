from deep_translator import GoogleTranslator
from gtts import gTTS
import gradio as gr
import os
import tempfile

# 🌍 Language code map
LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Bengali": "bn",
    "Kannada": "kn",
    "Gujarati": "gu",
    "Marathi": "mr",
    "Punjabi": "pa",
    "Malayalam": "ml",
    "Urdu": "ur",
    "Odia": "or"
}

# 🔤 Translate text using GoogleTranslator
def translate_text(text, target_lang_code):
    try:
        return GoogleTranslator(target=target_lang_code).translate(text)
    except Exception as e:
        print(f"[Translation Error] {e}")
        return "Translation failed."

# 🗣️ Use gTTS to generate voice (No microservice)
def use_gtts(text, lang_code):
    try:
        tts = gTTS(text=text, lang=lang_code)
        tmp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
        tts.save(tmp_file.name)
        return tmp_file.name
    except Exception as e:
        print(f"[gTTS Error] {e}")
        return ""

# 🎛️ Gradio handler
def handle_translation(input_text, target_language):
    lang_code = LANGUAGES.get(target_language, "en")
    translated = translate_text(input_text.strip(), lang_code)
    audio_path = use_gtts(translated, lang_code)
    return translated, audio_path if os.path.exists(audio_path) else None

# 🚀 Launch Gradio app
gr.Interface(
    fn=handle_translation,
    inputs=[
        gr.Textbox(label="Enter text in any language"),
        gr.Dropdown(choices=list(LANGUAGES.keys()), label="Translate to")
    ],
    outputs=[
        gr.Textbox(label="Translated Text"),
        gr.Audio(label="Voice Output")
    ],
    title="DEALDOX SOFTWARE PVT LTD 🌐 BHASHASETU: MULTILINGUAL AI TRANSLATOR WITH VOICE"
).launch()

