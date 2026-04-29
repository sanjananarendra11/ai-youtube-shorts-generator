from moviepy.editor import VideoFileClip, TextClip, CompositeVideoClip
import time
import os

os.environ["IMAGEMAGICK_BINARY"] = "/opt/homebrew/bin/magick"

def add_captions(video_path, selected_segments):
    video = VideoFileClip(video_path)

    text_clips = []
    current_time = 0

    for seg in selected_segments:
        duration = seg["end"] - seg["start"]

        if duration < 2 or current_time >= video.duration:
            continue

        safe_duration = min(duration, video.duration - current_time - 0.05)

        text = seg.get("text", "").strip()
        if not text:
            continue

        words = text.split()
        chunks = [" ".join(words[i:i+5]) for i in range(0, len(words), 5)]

        if not chunks:
            continue

        chunk_duration = safe_duration / len(chunks)

        for i, chunk in enumerate(chunks):
            txt = TextClip(
                chunk,
                fontsize=22,
                color='white',
                font='/System/Library/Fonts/Helvetica.ttc',
                size=(video.w * 0.85, None),
                method='caption'
            ).set_position(('center', 'bottom')) \
             .margin(bottom=20, opacity=0) \
             .set_start(current_time + i * chunk_duration) \
             .set_duration(chunk_duration)

            text_clips.append(txt)

        current_time += safe_duration

    final = CompositeVideoClip([video] + text_clips)

    output = f"final_{int(time.time())}.mp4"
    final.write_videofile(output)

    return output