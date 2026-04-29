from moviepy.editor import VideoFileClip
import time

def extract_audio(video_path):
    audio_file = f"audio_{int(time.time())}.wav"
    video = VideoFileClip(video_path)
    video.audio.write_audiofile(audio_file)
    return audio_file