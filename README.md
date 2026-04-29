# 🎬 AI-Based YouTube Shorts Generator

An AI-powered application that automatically converts long YouTube videos into engaging short-form videos (YouTube Shorts, Instagram Reels, etc.) with smart clip selection and automatic captions.

---

## 📌 Project Overview

Creating short videos manually from long-form YouTube content is time-consuming and requires editing skills. This project automates the complete workflow using Artificial Intelligence.

The system:

- Downloads YouTube videos
- Extracts audio
- Transcribes speech using OpenAI Whisper
- Identifies important video highlights
- Generates short videos (30–60 seconds)
- Adds synchronized captions automatically
- Provides final downloadable output through a clean Streamlit UI

This helps content creators, educators, marketers, and businesses generate professional short-form content quickly and efficiently.

---

## 🚀 Features

- 🔗 YouTube URL Input
- 📥 Automatic Video Download using yt-dlp
- 🎧 Audio Extraction using MoviePy
- 🧠 AI Speech-to-Text using OpenAI Whisper
- ✂️ Smart Short Video Generation
- 📝 Automatic Caption Generation
- 🎬 Final Captioned Video Output
- ⬇️ Download Final Short Video
- 🧹 Automatic Cleanup of Old Files

---

## 🛠️ Tech Stack

### Programming Language
- Python

### Frontend
- Streamlit

### AI Model
- OpenAI Whisper

### Video Processing
- MoviePy

### Video Downloading
- yt-dlp

### Caption Rendering
- ImageMagick

### Version Control
- Git + GitHub

---

## 📂 Project Structure

```text
shorts-generator/
│
├── app.py
│
├── utils/
│   ├── downloader.py
│   ├── audio.py
│   ├── ai.py
│   ├── video.py
│   ├── captions.py
│   ├── cleanup.py
│
├── .gitignore
├── requirements.txt
└── README.md
