import os
from pathlib import Path

import streamlit as st

# -------------------------------------------------------
# Page Configuration
# -------------------------------------------------------

st.set_page_config(
    page_title="🎬 AI Movie Trailer Studio",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -------------------------------------------------------
# Create Required Directories
# -------------------------------------------------------

FOLDERS = [
    "uploads",
    "temp",
    "output",
    "exports",
    "assets",
    "logs",
]

for folder in FOLDERS:
    Path(folder).mkdir(parents=True, exist_ok=True)

# -------------------------------------------------------
# Session State Initialization
# -------------------------------------------------------

DEFAULT_STATE = {
    "uploaded_videos": [],
    "timeline": [],
    "images": [],
    "audio_tracks": [],
    "voice_tracks": [],
    "text_layers": [],
    "effects": [],
    "subtitles": None,
    "template": None,
    "render_complete": False,
    "export_file": None,
}

for key, value in DEFAULT_STATE.items():
    if key not in st.session_state:
        st.session_state[key] = value

# -------------------------------------------------------
# Sidebar
# -------------------------------------------------------

with st.sidebar:

    st.title("🎬 Trailer Studio")

    st.markdown("---")

    st.success("Version 1.0")

    st.markdown("### Workflow")

    st.markdown("""
1. Upload Videos

2. Select Scenes

3. Add Images

4. Add Titles

5. Narration

6. Music

7. Effects

8. Subtitles

9. Export Trailer
""")

    st.markdown("---")

    st.info("Use the Pages menu in the sidebar to navigate.")

# -------------------------------------------------------
# Header
# -------------------------------------------------------

st.title("🎬 AI Movie Trailer Studio")

st.caption(
    "Create Hollywood-style movie trailers using Python, Streamlit, AI narration, "
    "video editing, subtitles, cinematic effects, and professional export."
)

st.divider()

# -------------------------------------------------------
# Features
# -------------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:

    st.subheader("🎥 Video Editing")

    st.markdown("""
- Upload Multiple Videos
- Trim Clips
- Split Videos
- Merge Videos
- Timeline Editing
- Rearrange Clips
""")

with col2:

    st.subheader("🎨 Cinematic Production")

    st.markdown("""
- Movie Titles
- Posters
- Image Overlay
- Logo Insertion
- Hollywood Transitions
- Visual Effects
""")

with col3:

    st.subheader("🤖 AI Features")

    st.markdown("""
- AI Narration
- Speech-to-Text
- Subtitle Generator
- Scene Detection
- Trailer Templates
- HD Export
""")

st.divider()

# -------------------------------------------------------
# Workflow Cards
# -------------------------------------------------------

workflow = [
    "📂 Upload",
    "🎬 Timeline",
    "🖼 Media",
    "📝 Titles",
    "🎙 Narration",
    "🎵 Music",
    "✨ Effects",
    "💬 Subtitles",
    "🎞 Export",
]

cols = st.columns(len(workflow))

for i, item in enumerate(workflow):
    with cols[i]:
        st.button(item, disabled=True, use_container_width=True)

st.divider()

# -------------------------------------------------------
# Project Status
# -------------------------------------------------------

st.subheader("Current Project")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Videos",
    len(st.session_state.uploaded_videos),
)

c2.metric(
    "Timeline Clips",
    len(st.session_state.timeline),
)

c3.metric(
    "Images",
    len(st.session_state.images),
)

c4.metric(
    "Audio Tracks",
    len(st.session_state.audio_tracks),
)

st.divider()

# -------------------------------------------------------
# Recent Activity
# -------------------------------------------------------

st.subheader("Project Overview")

st.write(
    """
This application allows you to create professional cinematic trailers.

Navigate using the **Pages** menu in the Streamlit sidebar.

Available modules include:

• Upload Videos

• Timeline Editor

• Image & Poster Insertion

• Cinematic Titles

• AI Narration

• Background Music

• Video Effects

• Subtitle Generator

• Trailer Templates

• Final Export
"""
)

st.info(
    "Complete each step from the sidebar to produce a final HD movie trailer."
)

# -------------------------------------------------------
# Footer
# -------------------------------------------------------

st.divider()

st.markdown(
    """
### 🚀 Technologies Used

- Streamlit
- MoviePy
- OpenCV
- FFmpeg
- Pillow
- Faster Whisper
- Edge-TTS
- NumPy
- Librosa
- Pydub
- ImageIO

---

**AI Movie Trailer Studio**

Designed for multimedia editing, cinematic storytelling, AI narration,
subtitle generation, and professional trailer production.
"""
)
