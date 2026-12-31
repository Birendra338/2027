import streamlit as st
import streamlit.components.v1 as components
import datetime
from zoneinfo import ZoneInfo

st.set_page_config(page_title="Happy New Year 2027!", page_icon="🎉", layout="centered")

st.markdown("""
<style>
.stApp {
    background: radial-gradient(ellipse at top, #18102b 0%, #0b0917 55%, #05040a 100%) !important;
}
.block-container {
    max-width: 480px !important;
    padding-top: 1.4rem !important;
    padding-bottom: 2.2rem !important;
    padding-left: 0.9rem !important;
    padding-right: 0.9rem !important;
    position: relative;
    z-index: 2;
}
#MainMenu, footer, header {visibility: hidden;}

.big-title {
    font-size: clamp(30px, 8vw, 40px);
    font-weight: 800;
    color: #FFD700;
    text-align: center;
    margin: 0;
    line-height: 1.15;
    text-shadow: 0 0 18px rgba(255, 215, 0, 0.35);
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
    background: rgba(255, 77, 109, 0.22);
    border: 1px solid rgba(255, 183, 3, 0.45);
    border-radius: 999px;
    padding: 6px 14px;
    width: fit-content;
    margin: 0 auto 12px;
}

div.stButton > button {
    width: 100%;
    min-height: 52px;
    border-radius: 14px !important;
    font-size: 17px !important;
    font-weight: 700 !important;
    border: 1px solid #FFD700 !important;
    background: linear-gradient(135deg, #2a183a, #4a1936) !important;
    color: #FFF5F8 !important;
}

@keyframes bannerPop {
    0% { transform: scale(0.6) translateY(16px); opacity: 0; }
    65% { transform: scale(1.06) translateY(-4px); opacity: 1; }
    100% { transform: scale(1) translateY(0); opacity: 1; }
}

.duku-banner {
    background: linear-gradient(135deg, #FF4D6D, #FF758F, #FFB703);
    color: #FFFFFF;
    padding: 20px 14px;
    border-radius: 18px;
    text-align: center;
    font-size: clamp(25px, 7.2vw, 33px);
    font-weight: 900;
    margin: 14px 0;
    box-shadow: 0 10px 28px rgba(255, 77, 109, 0.45);
    animation: bannerPop 0.65s ease-out;
}

.sticker-row {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    margin: 8px 0 16px;
}
.sticker-card {
    background: rgba(36, 27, 43, 0.86);
    padding: 12px 6px;
    border-radius: 14px;
    border: 1px solid #FF4D6D;
    text-align: center;
    backdrop-filter: blur(4px);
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
    background: rgba(30, 30, 46, 0.88);
    padding: 18px 16px;
    border-radius: 16px;
    border: 1px solid #FFD700;
    margin: 14px 0;
    backdrop-filter: blur(5px);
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

def render_night_sky_3d():
    components.html("""
    <script>
    (function() {
        const doc = window.parent.document;
        if (doc.getElementById('night-sky-3d')) return;

        const canvas = doc.createElement('canvas');
        canvas.id = 'night-sky-3d';
        canvas.style.cssText = `
            position: fixed;
            inset: 0;
            width: 100vw;
            height: 100vh;
            pointer-events: none;
            z-index: 0;
        `;
        doc.body.prepend(canvas);

        const ctx = canvas.getContext('2d');
        let w, h, cx, cy;
        const fov = 320;
        const starCount = 190;
        const stars = [];

        function resize() {
            w = canvas.width = window.parent.innerWidth;
            h = canvas.height = window.parent.innerHeight;
            cx = w / 2;
            cy = h / 2;
        }
        resize();
        window.parent.addEventListener('resize', resize);

        for (let i = 0; i < starCount; i++) {
            stars.push({
                x: (Math.random() - 0.5) * 1400,
                y: (Math.random() - 0.5) * 1400,
                z: Math.random() * 900 + 80,
                speed: 1.2 + Math.random() * 2.1,
                tint: Math.random() > 0.78 ? '#FFD700' : (Math.random() > 0.5 ? '#FFE5EC' : '#FFFFFF')
            });
        }

        let shootingStar = null;
        let tiltX = 0, tiltY = 0;

        window.parent.addEventListener('mousemove', (e) => {
            tiltX = (e.clientX / w - 0.5) * 90;
            tiltY = (e.clientY / h - 0.5) * 70;
        }, { passive: true });

        function spawnShootingStar() {
            shootingStar = {
                x: Math.random() * w * 0.8,
                y: Math.random() * h * 0.35,
                vx: 7 + Math.random() * 4,
                vy: 3.5 + Math.random() * 2.5,
                life: 1
            };
        }
        setInterval(() => {
            if (!shootingStar && Math.random() > 0.35) spawnShootingStar();
        }, 2800);

        function animate() {
            ctx.clearRect(0, 0, w, h);

            // Soft night glow horizon
            const grad = ctx.createRadialGradient(cx, h * 0.15, 20, cx, h * 0.5, Math.max(w, h) * 0.75);
            grad.addColorStop(0, 'rgba(115, 55, 145, 0.16)');
            grad.addColorStop(1, 'rgba(5, 4, 10, 0)');
            ctx.fillStyle = grad;
            ctx.fillRect(0, 0, w, h);

            // 3D starfield moving toward camera
            for (const s of stars) {
                s.z -= s.speed;
                if (s.z <= 20) {
                    s.x = (Math.random() - 0.5) * 1400;
                    s.y = (Math.random() - 0.5) * 1400;
                    s.z = 980;
                }
                const scale = fov / s.z;
                const sx = cx + (s.x + tiltX * (1 - s.z / 1000)) * scale;
                const sy = cy + (s.y + tiltY * (1 - s.z / 1000)) * scale;
                const size = Math.max(0.6, Math.min(3.4, scale * 1.45));
                const alpha = Math.max(0.15, Math.min(1, 1.15 - s.z / 1050));

                ctx.globalAlpha = alpha;
                ctx.fillStyle = s.tint;
                ctx.beginPath();
                ctx.arc(sx, sy, size, 0, Math.PI * 2);
                ctx.fill();
            }

            // Shooting star
            if (shootingStar) {
                ctx.globalAlpha = shootingStar.life;
                const tailX = shootingStar.x - shootingStar.vx * 9;
                const tailY = shootingStar.y - shootingStar.vy * 9;
                const streak = ctx.createLinearGradient(tailX, tailY, shootingStar.x, shootingStar.y);
                streak.addColorStop(0, 'rgba(255,255,255,0)');
                streak.addColorStop(1, '#FFD700');
                ctx.strokeStyle = streak;
                ctx.lineWidth = 2.2;
                ctx.beginPath();
                ctx.moveTo(tailX, tailY);
                ctx.lineTo(shootingStar.x, shootingStar.y);
                ctx.stroke();

                shootingStar.x += shootingStar.vx;
                shootingStar.y += shootingStar.vy;
                shootingStar.life -= 0.025;
                if (shootingStar.life <= 0) shootingStar = null;
            }

            ctx.globalAlpha = 1;
            requestAnimationFrame(animate);
        }
        animate();
    })();
    </script>
    """, height=0, width=0)

def trigger_surprise_fx():
    components.html("""
    <canvas id="fx" style="position:fixed;inset:0;width:100vw;height:100vh;pointer-events:none;z-index:9999;"></canvas>
    <script>
    const canvas = document.getElementById('fx');
    const ctx = canvas.getContext('2d');
    function resize() {
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
    }
    resize();
    window.addEventListener('resize', resize);

    const colors = ['#FF4D6D', '#FFD700', '#FF758F', '#4CC9F0', '#F72585', '#FFE66D'];
    const emojis = ['❤️', '💖', '✨', '🎆', '🥳', '💕'];
    const particles = [];

    for (let i = 0; i < 120; i++) {
        particles.push({
            kind: 'confetti',
            x: Math.random() * canvas.width,
            y: -20 - Math.random() * 260,
            vx: (Math.random() - 0.5) * 4,
            vy: 2.5 + Math.random() * 4.5,
            size: 6 + Math.random() * 7,
            rot: Math.random() * Math.PI * 2,
            vr: (Math.random() - 0.5) * 0.2,
            color: colors[Math.floor(Math.random() * colors.length)]
        });
    }

    for (let i = 0; i < 28; i++) {
        particles.push({
            kind: 'emoji',
            x: Math.random() * canvas.width,
            y: canvas.height + 20 + Math.random() * 140,
            vx: (Math.random() - 0.5) * 1.6,
            vy: -(2.2 + Math.random() * 3.2),
            size: 18 + Math.random() * 14,
            text: emojis[Math.floor(Math.random() * emojis.length)]
        });
    }

    const bursts = [
        [canvas.width * 0.25, canvas.height * 0.32],
        [canvas.width * 0.75, canvas.height * 0.28],
        [canvas.width * 0.5,  canvas.height * 0.22]
    ];
    bursts.forEach(([bx, by], bIdx) => {
        setTimeout(() => {
            for (let k = 0; k < 28; k++) {
                const angle = (Math.PI * 2 * k) / 28;
                const speed = 2 + Math.random() * 4.2;
                particles.push({
                    kind: 'spark',
                    x: bx,
                    y: by,
                    vx: Math.cos(angle) * speed,
                    vy: Math.sin(angle) * speed,
                    alpha: 1,
                    color: colors[(k + bIdx) % colors.length]
                });
            }
        }, bIdx * 280);
    });

    const start = performance.now();
    function frame(now) {
        const elapsed = now - start;
        ctx.clearRect(0, 0, canvas.width, canvas.height);

        for (const p of particles) {
            if (p.kind === 'confetti') {
                p.x += p.vx;
                p.y += p.vy;
                p.rot += p.vr;
                ctx.save();
                ctx.translate(p.x, p.y);
                ctx.rotate(p.rot);
                ctx.fillStyle = p.color;
                ctx.fillRect(-p.size / 2, -p.size / 4, p.size, p.size / 2);
                ctx.restore();
            } else if (p.kind === 'emoji') {
                p.x += p.vx;
                p.y += p.vy;
                ctx.font = `${p.size}px sans-serif`;
                ctx.fillText(p.text, p.x, p.y);
            } else if (p.kind === 'spark') {
                p.x += p.vx;
                p.y += p.vy;
                p.vy += 0.06;
                p.alpha -= 0.022;
                if (p.alpha > 0) {
                    ctx.globalAlpha = p.alpha;
                    ctx.fillStyle = p.color;
                    ctx.beginPath();
                    ctx.arc(p.x, p.y, 3.2, 0, Math.PI * 2);
                    ctx.fill();
                    ctx.globalAlpha = 1;
                }
            }
        }

        if (elapsed < 3800) {
            requestAnimationFrame(frame);
        } else {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
        }
    }
    requestAnimationFrame(frame);
    </script>
    """, height=0, width=0)

render_night_sky_3d()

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
    trigger_surprise_fx()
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
