import os
import whisper
from gtts import gTTS
import moviepy.editor
from moviepy.editor import VideoFileClip, AudioFileClip
from deep_translator import GoogleTranslator
import gradio as gr

# === Utilities ===

def extract_audio(video_path, audio_path="temp_audio.wav"):
    video = VideoFileClip(video_path)
    video.audio.write_audiofile(audio_path)
    return audio_path

def transcribe_audio(audio_path):
    model = whisper.load_model("base")  # Or "small"/"medium"
    result = model.transcribe(audio_path)
    return result["text"]

def translate_text(text, target_lang):
    return GoogleTranslator(source='auto', target=target_lang).translate(text)

def generate_tts(text, lang_code, output_path="translated_audio.mp3"):
    tts = gTTS(text=text, lang=lang_code)
    tts.save(output_path)
    return output_path

def merge_audio_with_video(video_path, audio_path, output_path="translated_video.mp4"):
    video = VideoFileClip(video_path)
    new_audio = AudioFileClip(audio_path)
    final = video.set_audio(new_audio)
    final.write_videofile(output_path, codec='libx264', audio_codec='aac')
    return output_path

# === Language map ===
lang_code_map = {
    "English": "en", "Hindi": "hi", "Telugu": "te", "Tamil": "ta",
    "Bengali": "bn", "Kannada": "kn", "Gujarati": "gu", "Marathi": "mr",
    "Punjabi": "pa", "Urdu": "ur", "Malayalam": "ml"
}

# === Main Pipeline ===
def translate_video(video_path, target_language):
    lang_code = lang_code_map[target_language]
    audio_path = extract_audio(video_path)
    original_text = transcribe_audio(audio_path)
    translated_text = translate_text(original_text, lang_code)
    tts_path = generate_tts(translated_text, lang_code)
    output_video = merge_audio_with_video(video_path, tts_path)
    return output_video

# === Gradio UI ===
iface = gr.Interface(
    fn=translate_video,
    inputs=[
        gr.Video(label="Upload a Video"),
        gr.Dropdown(
            list(lang_code_map.keys()),
            label="Select Target Language"
        )
    ],
    outputs=gr.Video(label="Translated Video Output"),
    title="BhashaSetu Video Translator",
    description="Upload a video to translate its speech into another Indian language."
)

if __name__ == "__main__":
    iface.launch()
