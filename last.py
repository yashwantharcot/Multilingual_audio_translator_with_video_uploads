import os
import whisper
from gtts import gTTS
from moviepy.editor import VideoFileClip, AudioFileClip
from deep_translator import GoogleTranslator
import gradio as gr
import tempfile

# === Language Mapping ===
LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "Marathi": "mr",
    "Bengali": "bn",
    "Punjabi": "pa",
    "Gujarati": "gu",
    "Urdu": "ur",
    "Odia": "or"
}

# === Shared Utility Functions ===
def translate_text(text, target_lang_code):
    try:
        return GoogleTranslator(target=target_lang_code).translate(text)
    except Exception as e:
        print(f"[Translation Error] {e}")
        return "Translation failed."

def use_gtts(text, lang_code):
    try:
        tts = gTTS(text=text, lang=lang_code)
        tmp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
        tts.save(tmp_file.name)
        return tmp_file.name
    except Exception as e:
        print(f"[gTTS Error] {e}")
        return ""

# === Text → Translation + TTS Tab ===
def handle_translation(input_text, target_language):
    lang_code = LANGUAGES.get(target_language, "en")
    translated = translate_text(input_text.strip(), lang_code)
    audio_path = use_gtts(translated, lang_code)
    return translated, audio_path if os.path.exists(audio_path) else None

text_translator_ui = gr.Interface(
    fn=handle_translation,
    inputs=[
        gr.Textbox(label="Enter text in any language"),
        gr.Dropdown(choices=list(LANGUAGES.keys()), label="Translate to")
    ],
    outputs=[
        gr.Textbox(label="Translated Text"),
        gr.Audio(label="Voice Output")
    ],
    title="DEALDOX SOFTWARE PVT LTD - [Text Translator + Voice]"
)

# === Video Translation + Subtitles Tab ===
def extract_audio(video_path, audio_path="temp_audio.wav"):
    video = VideoFileClip(video_path)
    video.audio.write_audiofile(audio_path)
    return audio_path

def transcribe_audio(audio_path):
    model = whisper.load_model("base")
    result = model.transcribe(audio_path)
    return result["text"], result["segments"]

def write_translated_srt(segments, lang_code, path="translated_subtitles.srt"):
    with open(path, "w", encoding="utf-8") as f:
        for i, segment in enumerate(segments, start=1):
            start = segment["start"]
            end = segment["end"]
            original_text = segment["text"].strip()

            try:
                translated_text = GoogleTranslator(target=lang_code).translate(original_text)
            except Exception as e:
                print(f"[Translation Error] {e}")
                translated_text = "Translation failed."

            def format_timestamp(seconds):
                hrs = int(seconds // 3600)
                mins = int((seconds % 3600) // 60)
                secs = int(seconds % 60)
                msec = int((seconds - int(seconds)) * 1000)
                return f"{hrs:02}:{mins:02}:{secs:02},{msec:03}"

            f.write(f"{i}\n")
            f.write(f"{format_timestamp(start)} --> {format_timestamp(end)}\n")
            f.write(f"{translated_text}\n\n")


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

def translate_video(video_path, target_language):
    lang_code = LANGUAGES.get(target_language, "en")
    audio_path = extract_audio(video_path)

    original_text, segments = transcribe_audio(audio_path)
    
    # Subtitle generation
    srt_path = "translated_subtitles.srt"
    write_translated_srt(segments, lang_code, srt_path)

    # Translate + TTS
    translated_text = translate_text(original_text, lang_code)
    tts_path = generate_tts(translated_text, lang_code)

    # Merge TTS audio
    merged_video_path = "merged_translated_video.mp4"
    merged_video = merge_audio_with_video(video_path, tts_path, merged_video_path)

    # Add subtitles using ffmpeg
    final_output = "translated_with_subtitles.mp4"
    os.system(f'ffmpeg -i "{merged_video}" -vf subtitles="{srt_path}" -c:a copy "{final_output}" -y')

    return final_output

video_translator_ui = gr.Interface(
    fn=translate_video,
    inputs=[
        gr.Video(label="Upload a Video"),
        gr.Dropdown(choices=list(LANGUAGES.keys()), label="Translate to")
    ],
    outputs=gr.Video(label="Translated Video with Subtitles"),
    title="DEALDOX SOFTWARE PVT LTD - [Video Translator + Subtitles]"
)

# === Combined App with Tabs ===
app = gr.TabbedInterface(
    interface_list=[text_translator_ui, video_translator_ui],
    tab_names=["Text Translation + TTS", "Video Translation + Subtitles"]
)

if __name__ == "__main__":
    app.launch()