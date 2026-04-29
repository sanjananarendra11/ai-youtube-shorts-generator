from moviepy.editor import VideoFileClip, concatenate_videoclips
import time

def create_smart_short(video_path, transcript):
    video = VideoFileClip(video_path)

    segments = transcript.get("segments", [])

    if not segments:
        return video_path, []

    target_min = 30
    target_max = 60

    n = len(segments)
    chunk_size = max(1, n // 6)

    selected_segments = []
    total_duration = 0

    for i in range(0, n, chunk_size):
        chunk = segments[i:min(i + chunk_size, n)]

        if not chunk:
            continue

        best_seg = max(chunk, key=lambda x: x.get("end", 0) - x.get("start", 0))

        start = best_seg.get("start", 0)
        end = best_seg.get("end", 0)
        duration = max(0, end - start)

        if duration < 2 or total_duration + duration > target_max:
            continue

        selected_segments.append(best_seg)
        total_duration += duration

    selected_segments = sorted(selected_segments, key=lambda x: x.get("start", 0))

    clips = [video.subclip(seg["start"], seg["end"]) for seg in selected_segments if seg["end"] > seg["start"]]

    if not clips:
        return video_path, []

    final_clip = concatenate_videoclips(clips)
    final_clip = final_clip.subclip(0, min(60, final_clip.duration))

    output = f"short_{int(time.time())}.mp4"
    final_clip.write_videofile(output)

    return output, selected_segments