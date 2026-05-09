# video.py
from moviepy.editor import VideoFileClip, AudioFileClip, TextClip, CompositeVideoClip
import os

def overlay_audio_on_video(video_path: str, audio_path: str, output_path: str):
    video = VideoFileClip(video_path)
    audio = AudioFileClip(audio_path)
    final = video.set_audio(audio)
    final.write_videofile(output_path, codec="libx264", audio_codec="aac")

def add_subtitles_to_video(video_path: str, subtitle_text: str, output_path: str):
    video = VideoFileClip(video_path)
    txt_clip = TextClip(subtitle_text, fontsize=24, color='white', bg_color='black')
    txt_clip = txt_clip.set_position(("bottom")).set_duration(video.duration)

    video_with_subs = CompositeVideoClip([video, txt_clip])
    video_with_subs.write_videofile(output_path, codec="libx264", audio_codec="aac")
