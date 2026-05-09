from gtts import gTTS
import gradio as gr
import os

def speak(text):
    tts = gTTS(text=text, lang='en')
    file_path = "output.mp3"
    tts.save(file_path)
    return file_path

demo = gr.Interface(
    fn=speak,
    inputs=gr.Textbox(label="Enter text"),
    outputs=gr.Audio(label="Generated Audio", type="filepath"),
    title="gTTS Voice Test"
)

demo.launch()
