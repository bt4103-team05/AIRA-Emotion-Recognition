import streamlit as st
import random

st.set_page_config(layout="wide")

# ---------- MOCK DATA FUNCTION ----------
def generate_mock_emotions():
    labels = ["Happy", "Sad", "Fear", "Angry", "Disgust", "Neutral"]

    # pick one dominant emotion
    current_emotion = random.choice(labels)
    current_confidence = round(random.uniform(0.55, 0.95), 3)

    # generate random scores for all emotions
    raw_scores = [random.random() for _ in labels]
    total = sum(raw_scores)
    scores = [x / total for x in raw_scores]

    # force current emotion to be dominant
    idx = labels.index(current_emotion)
    scores[idx] = current_confidence

    # redistribute remainder across others
    remaining = 1 - current_confidence
    other_raw = [random.random() for _ in range(len(labels) - 1)]
    other_total = sum(other_raw)

    j = 0
    for i in range(len(labels)):
        if i != idx:
            scores[i] = remaining * other_raw[j] / other_total
            j += 1

    emotion_scores = {
        label: round(score * 100, 1)
        for label, score in zip(labels, scores)
    }

    return current_emotion, round(current_confidence * 100, 1), emotion_scores


# ---------- STYLING ----------
st.markdown("""
<style>
.section-title {
    font-size: 26px;
    font-weight: 700;
    margin-bottom: 8px;
}
.inner-card {
    background: white;
    border: 1px solid #e0e0e0;
    border-radius: 14px;
    padding: 20px;
}
.small-card {
    background: white;
    border: 1px solid #e0e0e0;
    border-radius: 12px;
    padding: 14px;
    text-align: center;
}
.muted {
    color: gray;
}
.big-emotion {
    font-size: 40px;
    font-weight: 800;
}
</style>
""", unsafe_allow_html=True)


# ---------- DATA ----------
current_emotion, current_confidence, emotions = generate_mock_emotions()

# ---------- LIVE MONITORING SECTION ----------
outer = st.container(border=True)
with outer:
    st.markdown('<div class="section-title">Live Monitoring</div>', unsafe_allow_html=True)

    left, right = st.columns([1.2, 1], gap="medium")

    with left:
        inner = st.container(border=True)
        with inner:
            st.markdown(f"""
            <div class="muted">Current Emotion</div>
            <div class="big-emotion">{current_emotion}</div>
            <div style="margin-top:8px;">Confidence: <b>{current_confidence}%</b></div>
            """, unsafe_allow_html=True)

            st.progress(current_confidence / 100)

        c1, c2 = st.columns(2)
        with c1:
            st.markdown('<div class="small-card">🎥 Video Feed<br><b>● Active</b></div>', unsafe_allow_html=True)
        with c2:
            st.markdown('<div class="small-card">🎙️ Audio Feed<br><b>● Active</b></div>', unsafe_allow_html=True)

    with right:
        st.markdown("All Emotion Scores")
        emotions = {
            "Happy": 78.1,
            "Sad": 4.2,
            "Fear": 6.5,
            "Angry": 2.1,
            "Disgust": 3.4,
            "Neutral": 5.7
        }
        for emotion, score in emotions.items():
            st.markdown(f"""
            <div style="margin-bottom:12px;">
                <div style="display:flex; justify-content:space-between;">
                    <b>{emotion}</b>
                    <b>{score}%</b>
                </div>
                <div style="
                    width:100%;
                    height:10px;
                    background:#e9e9e9;
                    border-radius:888px;
                    overflow:hidden;
                    margin-top:6px;
                ">
                    <div style="
                        width:{score}%;
                        height:100%;
                        background:#4f46e5;
                        border-radius:888px;
                    "></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)