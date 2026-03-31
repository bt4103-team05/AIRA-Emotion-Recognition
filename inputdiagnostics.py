import streamlit as st
import random
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(layout="wide")

# ---------------------------
# Mock data
# ---------------------------
def generate_signal_history():
    times = [f"{h}:{m:02d}" for h, m in [(10,0),(10,5),(10,10),(10,15),(10,20),(10,25),(10,30)]]
    video = [random.randint(90, 100) for _ in times]
    audio = [random.randint(85, 98) for _ in times]
    return pd.DataFrame({
        "time": times,
        "video_signal": video,
        "audio_signal": audio
    })

df = generate_signal_history()

# ---------------------------
# Session state
# ---------------------------
if "selected_signal" not in st.session_state:
    st.session_state.selected_signal = "video"

# ---------------------------
# Styling
# ---------------------------
st.markdown("""
<style>
.section-title {
    font-size: 26px;
    font-weight: 700;
    margin-bottom: 12px;
}

.signal-card {
    background: white;
    border-radius: 16px;
    padding: 18px 20px;
    min-height: 140px;
}

.card-label {
    color: #7a7a7a;
    font-size: 16px;
    margin-bottom: 10px;
}

.card-value {
    font-size: 34px;
    font-weight: 800;
    line-height: 1;
    margin-bottom: 14px;
}

.progress-track {
    width: 100%;
    height: 12px;
    background: #e9e9e9;
    border-radius: 999px;
    overflow: hidden;
}

.progress-fill {
    height: 100%;
    background: #4f46e5;
    border-radius: 999px;
}

.card-button-wrap {
    margin-top: 10px;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------
# Values
# ---------------------------
latest_video = int(df["video_signal"].iloc[-1])
latest_audio = int(df["audio_signal"].iloc[-1])

video_selected = st.session_state.selected_signal == "video"
audio_selected = st.session_state.selected_signal == "audio"

video_border = "2px solid #111111" if video_selected else "1px solid #e0e0e0"
audio_border = "2px solid #111111" if audio_selected else "1px solid #e0e0e0"

# ---------------------------
# Input Diagnostics section
# ---------------------------
with st.container(border=True):
    st.markdown('<div class="section-title">Input Diagnostics</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2, gap="medium")

    with col1:
        st.markdown(f"""
        <div class="signal-card" style="border:{video_border};">
            <div class="card-label">🎥 Video Signal</div>
            <div class="card-value">{latest_video}%</div>
            <div class="progress-track">
                <div class="progress-fill" style="width:{latest_video}%;"></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div style="padding: 10px;"></div>', unsafe_allow_html=True)

        if st.button("Show Video Trend", key="video_btn", use_container_width=True):
            st.session_state.selected_signal = "video"
            st.rerun()

    with col2:
        st.markdown(f"""
        <div class="signal-card" style="border:{audio_border};">
            <div class="card-label">🎙️ Audio Signal</div>
            <div class="card-value">{latest_audio}%</div>
            <div class="progress-track">
                <div class="progress-fill" style="width:{latest_audio}%;"></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div style="padding: 10px;"></div>', unsafe_allow_html=True)

        if st.button("Show Audio Trend", key="audio_btn", use_container_width=True):
            st.session_state.selected_signal = "audio"
            st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    # ---------------------------
    # Graph
    # ---------------------------
    fig, ax = plt.subplots(figsize=(8, 3.8))

    if st.session_state.selected_signal == "video":
        y = df["video_signal"]
        title = "Video Signal Quality Over Time"
        ylabel = "Video Signal (%)"
    else:
        y = df["audio_signal"]
        title = "Audio Signal Quality Over Time"
        ylabel = "Audio Signal (%)"

    x = df["time"]

    # line
    ax.plot(x, y, linewidth=2.5, marker="o", markersize=6)

    # soft area fill under line
    ax.fill_between(x, y, alpha=0.15)

    # titles
    ax.set_title(title, fontsize=14, pad=12)
    ax.set_xlabel("Time", fontsize=11)
    ax.set_ylabel(ylabel, fontsize=11)

    # nicer y-axis range
    y_min = max(0, min(y) - 5)
    y_max = min(100, max(y) + 5)
    ax.set_ylim(y_min, y_max)

    # light horizontal grid only
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.grid(axis="x", visible=False)

    # remove ugly borders
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # cleaner ticks
    ax.tick_params(axis="x", labelrotation=30)
    ax.tick_params(axis="both", labelsize=10)

    plt.tight_layout()
    st.pyplot(fig)