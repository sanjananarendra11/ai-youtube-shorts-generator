import glob
import os

def cleanup_old_files():
    file_types = ["input_*.mp4", "short_*.mp4", "final_*.mp4", "audio_*.wav"]

    for pattern in file_types:
        for file in glob.glob(pattern):
            try:
                os.remove(file)
            except:
                pass