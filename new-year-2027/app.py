import streamlit as st
import datetime
from zoneinfo import ZoneInfo

st.set_page_config(page_title="Happy New Year 2027!", page_icon="🎉", layout="centered")

st.markdown("""
<style>
/* Mobile-first spacing & clean Streamlit chrome */
.block-container {
    max-width: 480px !important;
    padding-top: 1.4rem !important;
    padding-bottom: 2.2rem !important;
    padding-left: 0.9rem !important;
    padding-right: 0.9rem !important;
}
#MainMenu, footer, header {visibility: hidden;}

.big-title {
    font-size: clamp(30px, 8vw, 40px);
    font-weight: 800;
    color: #FFD700;
    text-align: center;
    margin: 0;
    line-height: 1.15;
}
.sub-text {
    font-size: clamp(15px, 4.3vw, 18px);
    text-align: center;
    color: #F3E8FF;
    margin: 8px 0 16px;
    line-height: 1.4;
}
.pill {
    text-align: center;
    font-size: 13px;
    color: #FFE5EC;
    background: rgba(255, 77, 109, 0.2);
    border: 1px solid rgba(255, 183, 3, 0.45);
    border-radius: 999px;
    padding: 6px 14px;
    width: fit-content;
    margin: 0 auto 12px;
}

/* Big tap-friendly button on mobile */
div.stButton > button {
    width: 100%;
    min-height: 52px;
    border-radius: 14px !important;
    font-size: 17px !important;
    font-weight: 700 !important;
    border: 1px solid #FFD700 !important;
}

.duku-banner {
    background: #FF4D6D;
    color: #FFFFFF;
    padding: 18px 14px;
    border-radius: 16px;
    text-align: center;
    font-size: clamp(24px, 7vw, 32px);
    font-weight: 800;
    margin: 14px 0;
}

/* Keep 3 stickers side-by-side even on small phones */
.sticker-row {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    margin: 8px 0 16px;
}
.sticker-card {
    background: #241B2B;
    padding: 12px 6px;
    border-radius: 14px;
    border: 1px solid #FF4D6D;
    text-align: center;
}
.sticker-emoji {
    font-size: 28px;
    line-height: 1.2;
}
.sticker-label {
    font-size: 12px;
    font-weight: 600;
    color: #FFE5EC;
    margin-top: 6px;
}

.card {
    background: #1E1E2E;
    padding: 18px 16px;
    border-radius: 16px;
    border: 1px solid #FFD700;
    margin: 14px 0;
}
.card h3 {
    margin-top: 0;
    font-size: 19px;
}
.card p {
    font-size: 15.5px;
    line-height: 1.6;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

ist = ZoneInfo("Asia/Kolkata")
now = datetime.datetime.now(ist)
rem = datetime.datetime(2027, 1, 1, 0, 0, 0, tzinfo=ist) - now

if rem.total_seconds() > 0:
    mins = int(rem.total_seconds() // 60)
    st.markdown(f'<div class="pill">⏳ 2027 mein bas <b>{mins // 60}h {mins % 60}m</b> baaki hain!</div>', unsafe_allow_html=True)
else:
    st.markdown('<div class="pill">✨ Happy New Year 2027!</div>', unsafe_allow_html=True)

st.markdown('<p class="big-title">🎉 Welcome to 2027! 🎉</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-text">Ek chhota sa surprise mere pyari Duku ke liye ✨</p>', unsafe_allow_html=True)

if st.button("Click here for 2027 Surprise! 🎁"):
    st.balloons()
    st.markdown('<div class="duku-banner">🥳 Happy New Year Duku! ❤️</div>', unsafe_allow_html=True)
    st.success("Naya saal dher saari khushiyan leke aaye! 💕")

st.markdown('<div style="font-size:18px;font-weight:700;margin:14px 0 4px;">💖 Love for Duku</div>', unsafe_allow_html=True)
st.markdown("""
<div class="sticker-row">
    <div class="sticker-card">
        <div class="sticker-emoji">💌</div>
        <div class="sticker-label">Forever Yours</div>
    </div>
    <div class="sticker-card">
        <div class="sticker-emoji">🔐</div>
        <div class="sticker-label">Heart Lock</div>
    </div>
    <div class="sticker-card">
        <div class="sticker-emoji">🤗</div>
        <div class="sticker-label">Warm Hugs</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="card">
    <h3>💌 Message for Duku</h3>
    <p>Tum meri life ka sabse beautiful part ho. Tumhari smile meri happiness hai aur tumhara saath meri favourite feeling.</p>
    <p>Bas hamesha aise hi mere saath rehna. ❤️</p>
    <p><b>You are my favourite person! 🫶💕</b></p>
</div>
""", unsafe_allow_html=True)
