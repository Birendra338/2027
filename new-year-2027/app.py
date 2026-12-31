import streamlit as st
import streamlit.components.v1 as components
import datetime
from zoneinfo import ZoneInfo

st.set_page_config(page_title="Happy New Year 2027!", page_icon="🎉", layout="centered")

if "surprise" not in st.session_state:
    st.session_state.surprise = False
if "play_balloons" not in st.session_state:
    st.session_state.play_balloons = False

st.markdown("""
<style>
.stApp {
    background: radial-gradient(ellipse at top, #18102b 0%, #090714 60%, #040308 100%) !important;
}
.block-container {
    max-width: 480px !important;
    padding-top: 0.6rem !important;
    padding-bottom: 2.2rem !important;
    padding-left: 0.9rem !important;
    padding-right: 0.9rem !important;
}
#MainMenu, footer, header {visibility: hidden;}

.pill {
    text-align: center;
    font-size: 13px;
    color: #FFE5EC;
    background: rgba(255, 77, 109, 0.22);
    border: 1px solid rgba(255, 183, 3, 0.45);
    border-radius: 999px;
    padding: 6px 14px;
    width: fit-content;
    margin: 0 auto 10px;
}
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
    margin: 8px 0 14px;
}

div.stButton > button {
    width: 100%;
    min-height: 52px;
    border-radius: 14px !important;
    font-size: 17px !important;
    font-weight: 700 !important;
    border: 1px solid #FFD700 !important;
    background: linear-gradient(135deg, #3a1638, #7a1c4b) !important;
    color: #FFF5F8 !important;
}

.duku-banner {
    background: linear-gradient(135deg, #FF4D6D, #FF758F, #FFB703);
    color: #FFFFFF;
    padding: 18px 14px;
    border-radius: 18px;
    text-align: center;
    font-size: clamp(24px, 7vw, 32px);
    font-weight: 900;
    margin: 12px 0;
    box-shadow: 0 10px 28px rgba(255, 77, 109, 0.45);
}

.scene-3d { perspective: 900px; }
.sticker-row {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    margin: 8px 0 14px;
}
.sticker-card-3d {
    background: rgba(36, 27, 43, 0.9);
    padding: 12px 6px;
    border-radius: 14px;
    border: 1px solid #FF4D6D;
    text-align: center;
    transform-style: preserve-3d;
    transition: transform 0.35s ease, box-shadow 0.35s ease;
    box-shadow: 0 10px 22px rgba(0, 0, 0, 0.45);
}
.sticker-card-3d:hover {
    transform: rotateY(14deg) rotateX(10deg) translateZ(12px);
    box-shadow: 0 16px 30px rgba(255, 77, 109, 0.35);
}
.sticker-emoji { font-size: 28px; line-height: 1.2; transform: translateZ(18px); }
.sticker-label { font-size: 12px; font-weight: 600; color: #FFE5EC; margin-top: 6px; }

.card-3d {
    background: rgba(30, 30, 46, 0.92);
    padding: 18px 16px;
    border-radius: 16px;
    border: 1px solid #FFD700;
    margin: 12px 0;
    transform-style: preserve-3d;
    transition: transform 0.35s ease;
    box-shadow: 0 14px 30px rgba(0, 0, 0, 0.5);
}
.card-3d:hover { transform: rotateX(4deg) rotateY(-4deg); }
.card-3d h3 { margin-top: 0; font-size: 19px; }
.card-3d p { font-size: 15.5px; line-height: 1.6; margin-bottom: 10px; }
</style>
""", unsafe_allow_html=True)

def three_d_stage(burst: bool):
    burst_js = "true" if burst else "false"
    components.html(f"""
    <!DOCTYPE html>
    <html>
    <head>
      <style>
        html, body {{ margin:0; padding:0; overflow:hidden; background:transparent; }}
        canvas {{ display:block; width:100%; height:245px; border-radius:16px; }}
      </style>
      <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
    </head>
    <body>
      <canvas id="c"></canvas>
      <script>
        const BURST = {burst_js};
        const canvas = document.getElementById('c');
        const renderer = new THREE.WebGLRenderer({{ canvas, alpha: true, antialias: true }});
        renderer.setSize(canvas.clientWidth, canvas.clientHeight, false);
        renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

        const scene = new THREE.Scene();
        const camera = new THREE.PerspectiveCamera(60, canvas.clientWidth / canvas.clientHeight, 0.1, 1000);
        camera.position.z = 18;

        // 3D Starfield
        const starCount = BURST ? 1500 : 900;
        const pos = new Float32Array(starCount * 3);
        const colors = new Float32Array(starCount * 3);
        for (let i = 0; i < starCount; i++) {{
          pos[i*3]     = (Math.random() - 0.5) * 95;
          pos[i*3 + 1] = (Math.random() - 0.5) * 65;
          pos[i*3 + 2] = (Math.random() - 0.5) * 95;
          const gold = Math.random() > 0.55;
          colors[i*3]     = 1.0;
          colors[i*3 + 1] = gold ? 0.85 : 0.45;
          colors[i*3 + 2] = gold ? 0.22 : 0.65;
        }}
        const starGeo = new THREE.BufferGeometry();
        starGeo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
        starGeo.setAttribute('color', new THREE.BufferAttribute(colors, 3));
        const stars = new THREE.Points(
          starGeo,
          new THREE.PointsMaterial({{ size: BURST ? 0.72 : 0.46, vertexColors: true, transparent: true, opacity: 0.98 }})
        );
        scene.add(stars);

        // 3D Moon + Orbit Ring
        const moon = new THREE.Mesh(
          new THREE.SphereGeometry(2.6, 32, 32),
          new THREE.MeshBasicMaterial({{ color: 0xffe5ec }})
        );
        moon.position.set(7.5, 4.2, -14);
        scene.add(moon);

        const ring = new THREE.Mesh(
          new THREE.TorusGeometry(4.2, 0.14, 16, 60),
          new THREE.MeshBasicMaterial({{ color: BURST ? 0xffd700 : 0xff4d6d, wireframe: true }})
        );
        ring.position.set(0, 0, -6);
        scene.add(ring);

        // 3D Star & Spark Burst on Surprise click
        let burstPoints = null, vels = null;
        if (BURST) {{
          const count = 420;
          const bPos = new Float32Array(count * 3);
          const bCol = new Float32Array(count * 3);
          vels = new Float32Array(count * 3);
          for (let i = 0; i < count; i++) {{
            const theta = Math.random() * Math.PI * 2;
            const phi = Math.acos(2 * Math.random() - 1);
            const speed = 0.08 + Math.random() * 0.26;
            vels[i*3]     = speed * Math.sin(phi) * Math.cos(theta);
            vels[i*3 + 1] = speed * Math.sin(phi) * Math.sin(theta);
            vels[i*3 + 2] = speed * Math.cos(phi);
            const isGold = i % 2 === 0;
            bCol[i*3]     = 1.0;
            bCol[i*3 + 1] = isGold ? 0.84 : 0.30;
            bCol[i*3 + 2] = isGold ? 0.10 : 0.48;
          }}
          const bGeo = new THREE.BufferGeometry();
          bGeo.setAttribute('position', new THREE.BufferAttribute(bPos, 3));
          bGeo.setAttribute('color', new THREE.BufferAttribute(bCol, 3));
          burstPoints = new THREE.Points(
            bGeo,
            new THREE.PointsMaterial({{ vertexColors: true, size: 0.95, transparent: true, opacity: 0.95 }})
          );
          scene.add(burstPoints);
        }}

        let dragX = 0, dragY = 0, isDown = false, px = 0, py = 0;
        canvas.addEventListener('pointerdown', e => {{ isDown = true; px = e.clientX; py = e.clientY; }});
        window.addEventListener('pointerup', () => {{ isDown = false; }});
        canvas.addEventListener('pointermove', e => {{
          if (!isDown) return;
          dragY += (e.clientX - px) * 0.01;
          dragX += (e.clientY - py) * 0.01;
          px = e.clientX; py = e.clientY;
        }});

        function animate() {{
          requestAnimationFrame(animate);
          stars.rotation.y += BURST ? 0.0055 : 0.0018;
          stars.rotation.x += BURST ? 0.0022 : 0.0007;
          ring.rotation.x += BURST ? 0.032 : 0.012;
          ring.rotation.y += BURST ? 0.042 : 0.018;
          moon.rotation.y += 0.006;

          camera.position.x += (dragY * 8 - camera.position.x) * 0.05;
          camera.position.y += (-dragX * 6 - camera.position.y) * 0.05;
          camera.lookAt(0, 0, -4);

          if (burstPoints) {{
            const arr = burstPoints.geometry.attributes.position.array;
            for (let i = 0; i < arr.length; i += 3) {{
              arr[i]   += vels[i];
              arr[i+1] += vels[i+1];
              arr[i+2] += vels[i+2];
              vels[i+1] -= 0.001;
              if (arr[i+1] < -14) {{
                arr[i] = 0; arr[i+1] = 0; arr[i+2] = 0;
                vels[i+1] = 0.08 + Math.random() * 0.14;
              }}
            }}
            burstPoints.geometry.attributes.position.needsUpdate = true;
          }}
          renderer.render(scene, camera);
        }}
        animate();
      </script>
    </body>
    </html>
    """, height=255)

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

three_d_stage(st.session_state.surprise)

if st.button("Click here for 2027 Surprise! 🎁"):
    st.session_state.surprise = True
    st.session_state.play_balloons = True
    st.rerun()

if st.session_state.play_balloons:
    st.balloons()
    st.session_state.play_balloons = False

if st.session_state.surprise:
    st.markdown('<div class="duku-banner">🥳 Happy New Year Duku! ❤️</div>', unsafe_allow_html=True)
    st.success("Naya saal dher saari khushiyan leke aaye apka leye! 💕")

st.markdown('<div style="font-size:18px;font-weight:700;margin:14px 0 4px;">💖 I Love you Duku</div>', unsafe_allow_html=True)
st.markdown("""
<div class="scene-3d">
  <div class="sticker-row">
    <div class="sticker-card-3d"><div class="sticker-emoji">💌</div><div class="sticker-label">Forever Yours</div></div>
    <div class="sticker-card-3d"><div class="sticker-emoji">🔐</div><div class="sticker-label">Heart Lock</div></div>
    <div class="sticker-card-3d"><div class="sticker-emoji">🤗</div><div class="sticker-label">Warm Hugs</div></div>
  </div>
  <div class="card-3d">
    <h3>💌 Message for Duku</h3>
    <p>Tum meri life ka sabse beautiful part ho. Tumhari smile meri happiness hai aur tumhara saath meri favourite feeling.</p>
    <p>Bas hamesha aise hi mere saath rehna. ❤️</p>
    <p><b>You are my favourite person! 🫶💕</b></p>
  </div>
</div>
""", unsafe_allow_html=True)
