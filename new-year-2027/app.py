import streamlit as st
import datetime
from zoneinfo import ZoneInfo

# Page setup
st.set_page_config(page_title="Happy New Year 2027!", page_icon="🎉", layout="centered")

# Light, clean animations (stickers bounce, card soft glow, banner pop-in)
st.markdown("""
    <style>
    @keyframes stickerBounce {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-6px); }
    }
    @keyframes popIn {
        0% { transform: scale(0.92); opacity: 0; }
        100% { transform: scale(1); opacity: 1; }
    }
    @keyframes softGlow {
        0%, 100% { box-shadow: 0 0 12px rgba(255, 215, 0, 0.25); }
        50% { box-shadow: 0 0 24px rgba(255, 77, 109, 0.45); }
    }
    .big-title {
        font-size: 42px;
        font-weight: bold;
        color: #FFD700;
        text-align: center;
        margin-bottom: 0;
    }
    .sub-text {
        font-size: 19px;
        text-align: center;
        color: #F3E8FF;
        margin-top: 6px;
    }
    .card {
        background-color: #1E1E2E;
        padding: 22px;
        border-radius: 16px;
        margin: 16px 0;
        border: 1px solid #FFD700;
        animation: softGlow 3.5s ease-in-out infinite;
    }
    .sticker-card {
        background-color: #241B2B;
        padding: 16px 12px;
        border-radius: 16px;
        border: 1px solid rgba(255, 77, 109, 0.55);
        text-align: center;
        height: 100%;
        transition: transform 0.25s ease;
    }
    .sticker-card:hover {
        transform: translateY(-5px) scale(1.03);
    }
    .sticker-svg {
        display: inline-block;
        animation: stickerBounce 2.6s ease-in-out infinite;
    }
    .sticker-delay-1 { animation-delay: 0s; }
    .sticker-delay-2 { animation-delay: 0.4s; }
    .sticker-delay-3 { animation-delay: 0.8s; }
    .sticker-caption {
        margin-top: 8px;
        font-size: 14px;
        font-weight: 600;
        color: #FFE5EC;
    }
    .duku-banner {
        background-color: #FF4D6D;
        color: #FFFFFF;
        padding: 20px;
        border-radius: 16px;
        text-align: center;
        font-size: 32px;
        font-weight: bold;
        margin: 16px 0;
        animation: popIn 0.45s ease-out;
    }
    .countdown-pill {
        text-align: center;
        font-size: 14px;
        color: #FFE5EC;
        background-color: rgba(255, 77, 109, 0.18);
        border: 1px solid rgba(255, 183, 3, 0.45);
        border-radius: 999px;
        padding: 6px 14px;
        width: fit-content;
        margin: 0 auto 12px auto;
    }
    </style>
""", unsafe_allow_html=True)

# Countdown to 2027 (IST)
ist = ZoneInfo("Asia/Kolkata")
now = datetime.datetime.now(ist)
new_year_2027 = datetime.datetime(2027, 1, 1, 0, 0, 0, tzinfo=ist)
remaining = new_year_2027 - now

if remaining.total_seconds() > 0:
    total_mins = int(remaining.total_seconds() // 60)
    hours = total_mins // 60
    minutes = total_mins % 60
    st.markdown(f'<div class="countdown-pill">⏳ 2027 mein bas <b>{hours}h {minutes}m</b> baaki hain!</div>', unsafe_allow_html=True)
else:
    st.markdown('<div class="countdown-pill">✨ 2027 shuru ho chuka hai!</div>', unsafe_allow_html=True)

# Title
st.markdown('<p class="big-title">🎉 Welcome to 2027! 🎉</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-text">Ek chhota sa surprise mere pyari Duku ke liye ✨</p>', unsafe_allow_html=True)

# Surprise sirf click karne par dikhega
col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
with col_btn2:
    surprise_clicked = st.button("Click here for 2027 Surprise! 🎁", use_container_width=True)

if surprise_clicked:
    st.balloons()
    st.snow()
    st.markdown('<div class="duku-banner">🥳 Happy New Year Duku! ❤️</div>', unsafe_allow_html=True)
    st.success("Naya saal dher saari khushiyan, success aur mast trips leke aaye! 💕")

# Love Stickers Section (SVG stickers with gentle bounce)
st.subheader("💖 Love for Duku")
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="sticker-card">
        <div class="sticker-svg sticker-delay-1">
            <svg width="86" height="86" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
                <rect x="12" y="24" width="76" height="54" rx="10" fill="#FFF0F5" stroke="#FF4D6D" stroke-width="4"/>
                <path d="M14 28 L50 56 L86 28" fill="none" stroke="#FF4D6D" stroke-width="4" stroke-linecap="round"/>
                <path d="M50 37 C46 31, 37 33, 37 40 C37 46, 50 54, 50 54 C50 54, 63 46, 63 40 C63 33, 54 31, 50 37 Z" fill="#FF2E63"/>
            </svg>
        </div>
        <div class="sticker-caption">Forever Yours</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="sticker-card">
        <div class="sticker-svg sticker-delay-2">
            <svg width="86" height="86" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
                <circle cx="50" cy="54" r="30" fill="#FFE5EC" stroke="#FF4D6D" stroke-width="4"/>
                <path d="M50 72 C50 72, 26 57, 26 42 C26 34, 34 29, 41 33 C45 35, 48 39, 50 42 C52 39, 55 35, 59 33 C66 29, 74 34, 74 42 C74 57, 50 72, 50 72 Z" fill="#FF4D6D"/>
                <circle cx="50" cy="51" r="5" fill="#FFD700"/>
                <rect x="47.5" y="51" width="5" height="10" rx="2" fill="#FFD700"/>
            </svg>
        </div>
        <div class="sticker-caption">Heart Lock</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="sticker-card">
        <div class="sticker-svg sticker-delay-3">
            <svg width="86" height="86" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
                <circle cx="35" cy="52" r="18" fill="#FF758F"/>
                <circle cx="65" cy="52" r="18" fill="#FF4D6D"/>
                <path d="M50 24 L53 31 L60 31 L54 35 L56 42 L50 38 L44 42 L46 35 L40 31 L47 31 Z" fill="#FFD700"/>
                <path d="M22 76 Q50 62 78 76" fill="none" stroke="#FFE5EC" stroke-width="4" stroke-linecap="round"/>
            </svg>
        </div>
        <div class="sticker-caption">Warm Hugs</div>
    </div>
    """, unsafe_allow_html=True)

# Personal Message Card
st.markdown("""
<div class="card">
    <h3>💌 Message for Duku</h3>
    <p>❤️ <b>For My Special Girl</b></p>
    <p>Tum meri life ka sabse beautiful part ho. Tumhari smile meri happiness hai aur tumhara saath meri favourite feeling.</p>
    <p>Bas hamesha aise hi mere saath rehna. ❤️</p>
    <p><b>You are my favourite person! 🫶💕</b></p>
</div>
""", unsafe_allow_html=True)
