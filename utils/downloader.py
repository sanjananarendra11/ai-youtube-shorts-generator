import yt_dlp
import time

def download_video(url):
    filename = f"input_{int(time.time())}.mp4"

    ydl_opts = {
        'format': 'mp4',
        'outtmpl': filename
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    return filename