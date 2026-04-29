import streamlit as st

from utils.downloader import download_video
from utils.audio import extract_audio
from utils.ai import transcribe_audio
from utils.video import create_smart_short
from utils.captions import add_captions
from utils.cleanup import cleanup_old_files

# MUST be first Streamlit command
st.set_page_config(page_title="AI Shorts Generator", page_icon="🎬", layout="centered")

# Minimal clean styling
st.markdown("""
<style>
.block-container {
    max-width: 700px;
    padding-top: 2rem;
}
.stButton>button {
    background-color: #ff4b4b;
    color: white;
    border-radius: 8px;
    height: 3em;
    width: 100%;
    font-weight: bold;
}
.stButton>button:hover {
    background-color: #ff2e2e;
}
</style>
""", unsafe_allow_html=True)

# Header (no HTML bugs)
st.markdown("<h1 style='text-align:center;'>🎬 AI Shorts Generator</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:gray;'>Turn long videos into engaging short reels instantly</p>", unsafe_allow_html=True)

st.markdown("---")

# Input section (NO div, NO white box)
st.markdown("### 🔗 Paste YouTube Link")

youtube_url = st.text_input(
    "YouTube URL",
    placeholder="https://youtube.com/...",
    label_visibility="collapsed"
)

generate = st.button("🚀 Generate Shorts")

# Processing
if generate:

    if youtube_url:
        try:
            cleanup_old_files()

            st.markdown("---")
            st.info("📥 Downloading video...")
            video_path = download_video(youtube_url)
            st.success("✅ Video downloaded")

            st.markdown("## 📹 Original Video")
            st.video(video_path)

            st.markdown("---")
            st.info("🎧 Extracting audio...")
            audio_path = extract_audio(video_path)
            st.success("✅ Audio extracted")

            st.info("🧠 Transcribing audio...")
            transcript = transcribe_audio(audio_path)
            st.success("✅ Transcription complete")

            st.markdown("---")
            st.info("✂️ Creating smart short...")
            short_path, selected_segments = create_smart_short(video_path, transcript)
            st.success("🎬 Short generated")

            st.markdown("## ✂️ Generated Short")
            st.video(short_path)

            st.markdown("---")
            st.info("📝 Adding captions...")
            captioned_video = add_captions(short_path, selected_segments)
            st.success("🎬 Final video ready")

            st.markdown("## 🎬 Final Output")
            st.video(captioned_video)

            with open(captioned_video, "rb") as f:
                st.download_button("⬇️ Download Short", f, file_name="short.mp4")

        except Exception as e:
            st.error(f"Error: {e}")

    else:
        st.warning("⚠️ Please enter a YouTube link")