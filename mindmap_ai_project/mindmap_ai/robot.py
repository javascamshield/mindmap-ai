"""Mindy, the cute little robot: SVG with several moods + all CSS (pastel theme)."""

MOODS = {
    "happy": "Drop a PDF here and I'll turn it into a mind map! 📄",
    "ready": "Yay, got it! Press the button and watch me work ✨",
    "thinking": "Hmm… reading and organizing your ideas…",
    "done": "Ta-da! Here's your mind map 🎉",
    "sad": "Oops… I couldn't read that. Try another file?",
}


def _face(mood: str) -> str:
    blush = ('<circle cx="62" cy="108" r="6" fill="#ffc2d6" opacity=".8"/>'
             '<circle cx="138" cy="108" r="6" fill="#ffc2d6" opacity=".8"/>')
    if mood in ("ready", "done"):      # excited: happy-arc eyes, open mouth, sparkles
        arcs = ('<path d="M73 95 Q82 80 91 95" stroke="#bde7ff" stroke-width="5" fill="none" stroke-linecap="round"/>'
                '<path d="M109 95 Q118 80 127 95" stroke="#bde7ff" stroke-width="5" fill="none" stroke-linecap="round"/>')
        mouth = '<path d="M89 102 Q100 124 111 102 Z" fill="#ffb3c7"/>'
        spark = ('<path class="mindy-spark" d="M24 52 l3 7 7 3 -7 3 -3 7 -3 -7 -7 -3 7 -3z" fill="#ffd8a8"/>'
                 '<path class="mindy-spark s2" d="M172 40 l3 7 7 3 -7 3 -3 7 -3 -7 -7 -3 7 -3z" fill="#bde0fe"/>')
        return arcs + mouth + blush + spark
    if mood == "thinking":
        eyes = ('<ellipse cx="85" cy="86" rx="8" ry="10" fill="#bde7ff"/><ellipse cx="121" cy="86" rx="8" ry="10" fill="#bde7ff"/>'
                '<circle cx="88" cy="82" r="3" fill="#fff"/><circle cx="124" cy="82" r="3" fill="#fff"/>')
        mouth = '<circle cx="100" cy="108" r="4.5" fill="#ffb3c7"/>'
        dots = ('<circle class="mindy-dot" cx="150" cy="30" r="5" fill="#b9a7e8"/>'
                '<circle class="mindy-dot d2" cx="164" cy="20" r="6.5" fill="#c9b8f5"/>'
                '<circle class="mindy-dot d3" cx="182" cy="8" r="8" fill="#d9cdfa"/>')
        return eyes + mouth + dots
    if mood == "sad":
        eyes = ('<ellipse cx="82" cy="92" rx="8" ry="10" fill="#bde7ff"/><ellipse cx="118" cy="92" rx="8" ry="10" fill="#bde7ff"/>'
                '<circle cx="84" cy="89" r="3" fill="#fff"/><circle cx="120" cy="89" r="3" fill="#fff"/>'
                '<path d="M70 83 L92 76" stroke="#bde7ff" stroke-width="3.5" stroke-linecap="round"/>'
                '<path d="M130 83 L108 76" stroke="#bde7ff" stroke-width="3.5" stroke-linecap="round"/>')
        mouth = '<path d="M90 111 Q100 102 110 111" stroke="#ffb3c7" stroke-width="4" fill="none" stroke-linecap="round"/>'
        tear = '<path class="mindy-tear" d="M126 100 q5 8 0 11 q-5 -3 0 -11z" fill="#8fd3ff"/>'
        return eyes + mouth + tear
    # happy (default): blinking eyes + a little wink every few seconds
    return ('<g class="mindy-eyes"><ellipse cx="82" cy="90" rx="9" ry="11" fill="#bde7ff"/>'
            '<circle cx="85" cy="86" r="3" fill="#fff"/></g>'
            '<g class="mindy-eyes eye-r"><ellipse cx="118" cy="90" rx="9" ry="11" fill="#bde7ff"/>'
            '<circle cx="121" cy="86" r="3" fill="#fff"/></g>'
            '<path class="eye-wink" opacity="0" d="M108 94 L128 90 M108 86 L128 90" stroke="#bde7ff" stroke-width="4.5" stroke-linecap="round" fill="none"/>'
            '<path d="M91 105 Q100 114 109 105" stroke="#ffb3c7" stroke-width="4" fill="none" stroke-linecap="round"/>'
            + blush)


def robot_svg(mood: str = "happy") -> str:
    bulb = "#ffd8a8" if mood == "thinking" else "#ffb3c7"
    return f"""
<svg viewBox="0 0 200 230" xmlns="http://www.w3.org/2000/svg" class="mindy-svg mood-{mood}">
  <g class="mindy-float">
    <line x1="100" y1="22" x2="100" y2="44" stroke="#b9a7e8" stroke-width="5" stroke-linecap="round"/>
    <circle cx="100" cy="18" r="9" fill="{bulb}" class="mindy-bulb"/>
    <rect x="40" y="44" width="120" height="92" rx="40" fill="#fdfcff" stroke="#c9b8f5" stroke-width="5"/>
    <rect x="28" y="76" width="14" height="30" rx="7" fill="#ffd8a8"/>
    <rect x="158" y="76" width="14" height="30" rx="7" fill="#ffd8a8"/>
    <rect x="56" y="64" width="88" height="52" rx="24" fill="#4a4063"/>
    {_face(mood)}
    <rect x="62" y="142" width="76" height="62" rx="26" fill="#fdfcff" stroke="#c9b8f5" stroke-width="5"/>
    <circle cx="100" cy="172" r="11" fill="#ffd8a8"/>
    <path d="M100 166 l3 5 6 1 -4.5 4 1 6 -5.5 -3 -5.5 3 1 -6 -4.5 -4 6 -1z" fill="#fff" opacity=".9"/>
    <g class="mindy-wave"><rect x="136" y="148" width="40" height="14" rx="7" fill="#fdfcff" stroke="#c9b8f5" stroke-width="4" transform="rotate(-30 140 155)"/></g>
    <rect x="24" y="150" width="40" height="14" rx="7" fill="#fdfcff" stroke="#c9b8f5" stroke-width="4" transform="rotate(25 60 157)"/>
    <rect x="72" y="204" width="20" height="16" rx="8" fill="#b9a7e8"/>
    <rect x="108" y="204" width="20" height="16" rx="8" fill="#b9a7e8"/>
  </g>
</svg>"""


def landing() -> str:
    """Big-screen greeting: tiny robot in the middle, tap to open the dashboard."""
    return f"""
<div class="landing">
  <div class="mindy-brand">MindMap AI</div>
  <div class="mindy-bubble">Hi! What's for today? 🌸</div>
  {robot_svg("happy")}
  <div class="mindy-tap">✨ tap me ✨</div>
</div>"""


def dock(mood: str, text: str | None = None) -> str:
    """Robot parked in the bottom-left corner with a speech bubble."""
    text = text or MOODS.get(mood, MOODS["happy"])
    return f"""<div class="dock">{robot_svg(mood)}<div class="mindy-bubble side">{text}</div></div>"""


CSS = """
<style>
.stApp{
  background:
    radial-gradient(circle at 12% 18%, #d9f7e6 0, transparent 38%),
    radial-gradient(circle at 88% 12%, #ffe1ec 0, transparent 40%),
    radial-gradient(circle at 80% 85%, #e4dcff 0, transparent 42%),
    radial-gradient(circle at 15% 88%, #fff0cf 0, transparent 40%),
    radial-gradient(circle at 50% 50%, #dff1ff 0, transparent 55%),
    #fffafc;
  background-attachment: fixed;
}
[data-testid="stHeader"],[data-testid="stToolbar"],[data-testid="stSidebar"],[data-testid="collapsedControl"],
[data-testid="stSidebarCollapsedControl"],#MainMenu,footer{display:none !important}
.block-container{max-width:920px;padding-top:1.5rem;padding-bottom:9rem}
h1,h2,h3,p,label,span{color:#4a4063}

/* ---------- landing ---------- */
.landing{position:fixed;top:50%;left:50%;transform:translate(-50%,-50%);text-align:center;
  pointer-events:none;z-index:10;width:320px}
.landing .mindy-svg{width:170px;filter:drop-shadow(0 12px 18px rgba(185,167,232,.5))}
.mindy-brand{font-weight:800;letter-spacing:.12em;color:#b9a7e8;font-size:.85rem;margin-bottom:.8rem;text-transform:uppercase}
.mindy-tap{margin-top:.3rem;color:#a08bd9;font-weight:700;animation:pulse 1.6s ease-in-out infinite}
.st-key-open_btn{position:fixed !important;top:50%;left:50%;transform:translate(-50%,-48%);
  width:250px;height:360px;z-index:999}
.st-key-open_btn,.st-key-open_btn [data-testid="stButton"],.st-key-open_btn button{width:100% !important;height:100% !important}
.st-key-open_btn button{opacity:0;cursor:pointer}

/* ---------- speech bubbles ---------- */
.mindy-bubble{position:relative;display:inline-block;background:#fff;border:3px solid #e4dcff;border-radius:22px;
  padding:.65rem 1.1rem;color:#4a4063;font-weight:600;box-shadow:0 6px 16px rgba(185,167,232,.25);margin-bottom:14px}
.mindy-bubble::after{content:"";position:absolute;left:50%;bottom:-11px;width:16px;height:16px;background:#fff;
  border-right:3px solid #e4dcff;border-bottom:3px solid #e4dcff;transform:translateX(-50%) rotate(45deg)}
.landing .mindy-bubble{font-size:1.25rem;animation:pop .7s ease-out}

/* ---------- dock (bottom-left) ---------- */
.dock{position:fixed;left:16px;bottom:12px;z-index:900;display:flex;align-items:flex-end;gap:6px;pointer-events:none;max-width:90vw}
.dock .mindy-svg{width:112px;flex:none;filter:drop-shadow(0 8px 12px rgba(185,167,232,.5))}
.dock .mindy-bubble.side{margin-bottom:62px;max-width:260px;font-size:.92rem}
.dock .mindy-bubble.side::after{left:-9px;bottom:18px;transform:rotate(135deg);}
@media(max-width:640px){.dock .mindy-svg{width:84px}.dock .mindy-bubble.side{max-width:190px;font-size:.8rem}}

/* ---------- dashboard ---------- */
.dash-title{font-size:2.1rem;font-weight:800;color:#4a4063;margin:.2rem 0 0}
.dash-sub{color:#7d72a0;margin-bottom:1rem}
[data-testid="stFileUploaderDropzone"]{background:#fff;border:3px dashed #d4c4fb;border-radius:20px}
[data-testid="stVerticalBlockBorderWrapper"]{background:rgba(255,255,255,.7);border:2px solid #efe8ff !important;border-radius:22px}
textarea{border-radius:14px !important}
.stButton>button,.stDownloadButton>button{background:#ffd6e5;color:#4a4063;border:2px solid #ffc2d6;border-radius:16px;font-weight:700}
.stButton>button:hover,.stDownloadButton>button:hover{background:#ffc2d6;border-color:#f4a6c0;color:#4a4063}
.stButton>button:disabled{background:#f3ecff;border-color:#e4dcff;color:#b3a9cf}

/* ---------- robot animations ---------- */
.mindy-float{animation:float 3s ease-in-out infinite}
.mindy-eyes{animation:blink 4.5s infinite;transform-origin:100px 90px}
.mindy-bulb{animation:glow 1.8s ease-in-out infinite}
.mindy-wave{transform-origin:140px 155px}
.mood-happy .mindy-wave,.mood-done .mindy-wave,.mood-ready .mindy-wave{animation:wave 1.2s ease-in-out infinite}
.mood-thinking .mindy-float{animation:think 1.6s ease-in-out infinite}
.mood-sad .mindy-float{animation:droop 3.5s ease-in-out infinite}
.mood-ready .mindy-float,.mood-done .mindy-float{animation:hop .9s ease-in-out infinite}
.eye-r{animation:blink 4.5s infinite, eyeR 7s infinite}
.eye-wink{animation:winkShow 7s infinite}
.mindy-spark{animation:twinkle 1.1s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
.mindy-spark.s2{animation-delay:.5s}
.mindy-dot{animation:dots 1.4s ease-in-out infinite}.mindy-dot.d2{animation-delay:.25s}.mindy-dot.d3{animation-delay:.5s}
.mindy-tear{animation:tear 2s ease-in infinite}
@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-8px)}}
@keyframes hop{0%,100%{transform:translateY(0)}40%{transform:translateY(-16px)}}
@keyframes think{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}
@keyframes droop{0%,100%{transform:translateY(3px)}50%{transform:translateY(7px)}}
@keyframes blink{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.1)}}
@keyframes eyeR{0%,72%,80%,100%{opacity:1}74%,78%{opacity:0}}
@keyframes winkShow{0%,72%,80%,100%{opacity:0}74%,78%{opacity:1}}
@keyframes glow{0%,100%{opacity:1}50%{opacity:.45}}
@keyframes wave{0%,100%{transform:rotate(0)}50%{transform:rotate(-18deg)}}
@keyframes twinkle{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.3;transform:scale(.6)}}
@keyframes dots{0%,100%{opacity:.25}50%{opacity:1}}
@keyframes tear{0%{opacity:0;transform:translateY(0)}30%{opacity:1}100%{opacity:0;transform:translateY(14px)}}
@keyframes pulse{0%,100%{opacity:.55}50%{opacity:1}}
@keyframes pop{0%{transform:scale(.6);opacity:0}70%{transform:scale(1.06)}100%{transform:scale(1);opacity:1}}
</style>
"""
