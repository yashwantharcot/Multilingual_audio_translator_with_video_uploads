from gtts import gTTS
import tempfile
import os
import requests


tts = gTTS(text="नमस्ते भारत", lang='hi')
tts.save("output.mp3")
os.system("start output.mp3")

# Replace this with your actual XTTS function
def use_xtts(text, lang):
    print(f"[XTTS] Synthesizing voice for: {lang}")
    # Your XTTS code goes here

import pygame
import time

from gtts import gTTS
import os

def use_gtts(text, lang):
    print(f"[gTTS] Input Text: {text}")
    print(f"[gTTS] Language: {lang}")
    
    tts = gTTS(text=text, lang=lang)
    output_file = "gtts_output.mp3"
    tts.save(output_file)

    # Check if file is saved
    if os.path.exists(output_file):
        print(f"[gTTS] Audio saved at: {output_file}")
    else:
        print("[gTTS] Failed to save audio.")

    return output_file



 # For Windows

def generate_voice(text, lang):
    try:
        if lang in ['hi', 'en']:
            print(f"Using XTTS for {lang}")
            use_xtts(text, lang)
        elif lang in ['bn', 'te', 'mr', 'ta', 'ur', 'gu', 'kn', 'ml', 'pa']:
            print(f"Using gTTS for {lang}")
            use_gtts(text, lang)
    except Exception as e:
        print(f"[TTS Request Error]: {e}")
