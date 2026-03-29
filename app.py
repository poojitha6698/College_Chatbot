import streamlit as st
from datetime import datetime
from nlp_engine import get_answer

st.set_page_config(
    page_title="CVR AI Assistant",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=Syne:wght@700;800&display=swap');
#MainMenu, footer, header { visibility: hidden; height: 0; }
.block-container { padding-top:0!important; padding-bottom:0!important; padding-left:0!important; padding-right:0!important; max-width:100%!important; }
section[data-testid="stSidebar"] { display:none!important; }
[data-testid="stAppViewContainer"] { background:#070d1a!important; }
[data-testid="stVerticalBlock"] { gap:0!important; }
[data-testid="stVerticalBlock"] > div { padding:0!important; }
div[data-testid="stForm"] { border:none!important; padding:0!important; background:transparent!important; }
.element-container { margin:0!important; padding:0!important; }

:root {
  --bg:#070d1a; --bg2:#0d1526; --bg3:#111e35; --bg4:#192640;
  --teal:#00d4aa; --teal-dim:rgba(0,212,170,0.12); --teal-bdr:rgba(0,212,170,0.28);
  --violet:#7c6af7; --violet-dim:rgba(124,106,247,0.12);
  --text:#e8f0f8; --text2:#7a90b0; --text3:#3d5070;
  --bdr:rgba(255,255,255,0.06); --r:14px; --r-lg:20px; --r-xl:28px;
}

.shell { font-family:'Space Grotesk',sans-serif; color:var(--text); min-height:100vh; background:var(--bg); position:relative; overflow:hidden; }
.shell::before { content:''; position:fixed; inset:0; pointer-events:none; z-index:0;
  background: radial-gradient(ellipse 70% 55% at 5% 0%, rgba(0,212,170,0.07) 0%, transparent 55%),
    radial-gradient(ellipse 55% 45% at 95% 100%, rgba(124,106,247,0.08) 0%, transparent 55%); }
.pi { position:relative; z-index:1; }

.top-strip { width:100%; display:flex; align-items:center; justify-content:space-between;
  padding:0.85rem 1.5rem; border-bottom:1px solid var(--bdr);
  background:rgba(7,13,26,0.95); backdrop-filter:blur(12px); }
.tbrand { display:flex; align-items:center; gap:0.7rem; }
.bico { width:36px; height:36px; border-radius:10px;
  background:linear-gradient(135deg,#00d4aa,#0099aa);
  display:flex; align-items:center; justify-content:center;
  font-family:'Syne',sans-serif; font-size:13px; font-weight:800; color:#070d1a; }
.bname { font-family:'Syne',sans-serif; font-size:0.95rem; font-weight:700; }
.btag  { font-size:0.68rem; color:var(--text3); margin-top:-2px; }
.opill { display:inline-flex; align-items:center; gap:5px; font-size:0.68rem; color:var(--teal);
  background:var(--teal-dim); border:1px solid var(--teal-bdr); border-radius:100px; padding:0.22rem 0.7rem; }
.odot  { width:6px; height:6px; border-radius:50%; background:var(--teal); animation:blink 2s infinite; }
@keyframes blink { 0%,100%{opacity:1;}50%{opacity:0.3;} }

.hero { width:100%; max-width:620px; margin:0 auto; padding:2rem 1.5rem 0; text-align:center; }
.hbadge { display:inline-flex; align-items:center; gap:0.4rem;
  background:var(--teal-dim); border:1px solid var(--teal-bdr); border-radius:100px;
  padding:0.28rem 0.85rem; font-size:0.7rem; font-weight:600; color:var(--teal);
  letter-spacing:0.04em; text-transform:uppercase; margin-bottom:1rem; }
.hlive { width:5px; height:5px; border-radius:50%; background:var(--teal); animation:blink 2s infinite; }
.htitle { font-family:'Syne',sans-serif; font-size:clamp(1.85rem,5.5vw,2.8rem);
  font-weight:800; line-height:1.1; letter-spacing:-0.03em; margin:0 0 0.65rem; }
.hteal { color:var(--teal); }
.hsub  { font-size:0.9rem; color:var(--text2); line-height:1.6; max-width:400px; margin:0 auto 1.5rem; }

.illus-wrap { width:100%; max-width:500px; margin:0 auto 1.25rem;
  border-radius:var(--r-lg); overflow:hidden; border:1px solid var(--bdr); background:var(--bg2); }

.acard { background:var(--bg2); border:1px solid var(--bdr); border-radius:var(--r-xl); padding:1.75rem 1.75rem; }
.awrap { width:100%; max-width:400px; margin:0 auto; padding:0 1rem 2rem; }

.divl { display:flex; align-items:center; gap:0.75rem; color:var(--text3); font-size:0.73rem; margin:0.9rem 0; }
.divl::before,.divl::after { content:''; flex:1; height:1px; background:var(--bdr); }

[data-testid="stTextInput"] input {
  background:var(--bg3)!important; border:1px solid rgba(255,255,255,0.08)!important;
  border-radius:10px!important; color:var(--text)!important;
  font-family:'Space Grotesk',sans-serif!important; font-size:0.9rem!important;
  padding:0.72rem 1rem!important; box-shadow:none!important; caret-color:var(--teal)!important; }
[data-testid="stTextInput"] input:focus { border-color:var(--teal-bdr)!important; box-shadow:0 0 0 3px rgba(0,212,170,0.08)!important; }
[data-testid="stTextInput"] input::placeholder { color:var(--text3)!important; }
[data-testid="stTextInput"] label { color:var(--text2)!important; font-size:0.73rem!important; font-weight:600!important; letter-spacing:0.05em!important; text-transform:uppercase!important; font-family:'Space Grotesk',sans-serif!important; }
[data-testid="stTextInput"] { margin-bottom:0.65rem!important; }

.stButton > button { font-family:'Space Grotesk',sans-serif!important; font-weight:600!important; font-size:0.88rem!important; border-radius:10px!important; width:100%!important; transition:all 0.18s!important; letter-spacing:0.01em!important; }
.bp  .stButton>button { background:linear-gradient(135deg,#00d4aa,#0099aa)!important; color:#070d1a!important; border:none!important; padding:0.75rem!important; box-shadow:0 4px 20px rgba(0,212,170,0.22)!important; }
.bp  .stButton>button:hover { transform:translateY(-1px)!important; box-shadow:0 6px 26px rgba(0,212,170,0.32)!important; }
.bg  .stButton>button { background:transparent!important; color:var(--text2)!important; border:1px solid rgba(255,255,255,0.1)!important; padding:0.72rem!important; }
.bg  .stButton>button:hover { background:var(--bg3)!important; color:var(--text)!important; border-color:var(--teal-bdr)!important; }
.bd  .stButton>button { background:transparent!important; color:#f87171!important; border:1px solid rgba(248,113,113,0.25)!important; padding:0.72rem!important; }
.bd  .stButton>button:hover { background:rgba(248,113,113,0.07)!important; }
.bs  .stButton>button { background:var(--bg3)!important; color:var(--text2)!important; border:1px solid var(--bdr)!important; padding:0.45rem 0.75rem!important; font-size:0.75rem!important; }
.bs  .stButton>button:hover { border-color:var(--teal-bdr)!important; color:var(--teal)!important; }
.bsend .stButton>button { background:linear-gradient(135deg,#00d4aa,#0099aa)!important; color:#070d1a!important; border:none!important; padding:0.68rem!important; box-shadow:0 3px 14px rgba(0,212,170,0.2)!important; }
.bback .stButton>button { background:transparent!important; color:var(--text3)!important; border:none!important; font-size:0.8rem!important; padding:0.35rem 0.5rem!important; text-align:left!important; width:auto!important; }
.bback .stButton>button:hover { color:var(--text)!important; }

.hdr { display:flex; align-items:center; gap:0.75rem; padding:0.85rem 1.25rem;
  background:var(--bg2); border-bottom:1px solid var(--bdr); }
.hdr-r { margin-left:auto; display:flex; align-items:center; gap:0.6rem; }
.upill { display:inline-flex; align-items:center; gap:0.5rem; background:var(--bg3);
  border:1px solid var(--bdr); border-radius:100px; padding:0.25rem 0.7rem 0.25rem 0.25rem; font-size:0.73rem; color:var(--text2); }
.uav { width:26px; height:26px; border-radius:50%; background:linear-gradient(135deg,#00d4aa,#0099aa);
  display:inline-flex; align-items:center; justify-content:center; font-size:0.63rem; font-weight:700; color:#070d1a; }

.gbnd { padding:1.25rem 1.25rem 0; max-width:660px; margin:0 auto; }
.cg { display:grid; grid-template-columns:repeat(3,1fr); gap:0.45rem; margin:0.75rem 0 1.25rem; }
.tc { background:var(--bg3); border:1px solid var(--bdr); border-radius:10px; padding:0.55rem 0.75rem;
  font-size:0.76rem; color:var(--text2); display:flex; align-items:center; gap:0.4rem; }
.ac { display:flex; align-items:center; gap:0.85rem; padding:0.85rem 1.05rem;
  background:var(--bg3); border:1px solid var(--bdr); border-radius:var(--r); margin-bottom:0.5rem; }
.ai { width:38px; height:38px; border-radius:10px; display:flex; align-items:center; justify-content:center; font-size:1rem; flex-shrink:0; }
.at { font-size:0.88rem; font-weight:600; }
.ad { font-size:0.72rem; color:var(--text3); margin-top:1px; }
.aa { margin-left:auto; color:var(--text3); }

.msgs { padding:1.25rem; display:flex; flex-direction:column; gap:0.8rem; }
.mr   { display:flex; gap:0.6rem; align-items:flex-start; }
.mr.user { flex-direction:row-reverse; }
.mav { width:30px; height:30px; border-radius:50%; display:flex; align-items:center; justify-content:center;
  font-size:0.66rem; font-weight:700; flex-shrink:0; margin-top:2px; }
.mr.bot  .mav { background:var(--teal-dim); border:1px solid var(--teal-bdr); color:var(--teal); }
.mr.user .mav { background:linear-gradient(135deg,#7c6af7,#4f3fbc); color:#fff; }
.bbl { max-width:80%; padding:0.68rem 0.95rem; border-radius:15px; font-size:0.87rem; line-height:1.65; }
.mr.bot  .bbl { background:var(--bg3); border:1px solid var(--bdr); border-bottom-left-radius:4px; color:var(--text); }
.mr.user .bbl { background:linear-gradient(135deg,#7c6af7,#4f3fbc); border-bottom-right-radius:4px; color:#fff; }
.mts { font-size:0.63rem; color:var(--text3); margin-top:3px; }

.ec { text-align:center; padding:2.5rem 1rem; color:var(--text3); }

.qbar { display:flex; flex-wrap:wrap; gap:0.38rem; padding:0.65rem 1.25rem; border-top:1px solid var(--bdr); background:var(--bg2); }
.qc   { padding:0.26rem 0.8rem; border-radius:100px; background:var(--bg3); border:1px solid var(--bdr);
  font-size:0.73rem; color:var(--text2); cursor:pointer; }
.iz   { padding:0.7rem 1.25rem 0.9rem; background:var(--bg2); border-top:1px solid var(--bdr); }

.hl  { display:flex; gap:0.6rem; align-items:flex-start; padding:0.72rem 0.95rem;
  background:var(--bg2); border:1px solid var(--bdr); border-radius:var(--r); margin-bottom:0.42rem; }
.hr  { font-size:0.63rem; font-weight:700; text-transform:uppercase; letter-spacing:0.08em;
  padding:0.16rem 0.55rem; border-radius:100px; flex-shrink:0; margin-top:2px; }
.hr.user { background:rgba(124,106,247,0.14); color:#a89cf7; }
.hr.bot  { background:var(--teal-dim); color:var(--teal); }
.ht { font-size:0.82rem; color:var(--text2); line-height:1.5; }

.al { padding:0.55rem 0.85rem; border-radius:8px; font-size:0.82rem; margin-bottom:0.65rem; }
.ae { background:rgba(248,113,113,0.1); border:1px solid rgba(248,113,113,0.25); color:#f87171; }
.ao { background:rgba(0,212,170,0.1);   border:1px solid rgba(0,212,170,0.25);   color:#00d4aa; }

@keyframes fu { from{opacity:0;transform:translateY(8px);}to{opacity:1;transform:translateY(0);} }
.shell { animation:fu 0.3s ease; }
@media(max-width:480px){ .cg{grid-template-columns:1fr 1fr;} .htitle{font-size:1.8rem;} }
</style>
""", unsafe_allow_html=True)

# ── Session state (unchanged) ──
for key, default in {"page":"landing","nav_history":[],"user":None,"messages":[]}.items():
    if key not in st.session_state:
        st.session_state[key] = default

def go(page):
    st.session_state.nav_history.append(st.session_state.page)
    st.session_state.page = page
    st.rerun()

def go_back():
    if st.session_state.nav_history:
        st.session_state.page = st.session_state.nav_history.pop()
        st.rerun()

def now_str():
    return datetime.now().strftime("%I:%M %p")

# ── SVG assets ──
LANDING_SVG = """<svg viewBox="0 0 480 200" xmlns="http://www.w3.org/2000/svg" style="width:100%;display:block;">
  <defs>
    <linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#0d1526"/><stop offset="100%" stop-color="#111e35"/></linearGradient>
    <linearGradient id="tg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#00d4aa"/><stop offset="100%" stop-color="#0099aa"/></linearGradient>
    <linearGradient id="vg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#7c6af7"/><stop offset="100%" stop-color="#4f3fbc"/></linearGradient>
  </defs>
  <rect width="480" height="200" fill="url(#sk)"/>
  <circle cx="30" cy="18" r="1" fill="#00d4aa" opacity="0.6"/><circle cx="80" cy="8" r="0.8" fill="#fff" opacity="0.35"/>
  <circle cx="160" cy="13" r="1.1" fill="#7c6af7" opacity="0.5"/><circle cx="240" cy="6" r="0.9" fill="#fff" opacity="0.3"/>
  <circle cx="320" cy="11" r="1" fill="#00d4aa" opacity="0.4"/><circle cx="420" cy="7" r="0.8" fill="#fff" opacity="0.4"/>
  <circle cx="460" cy="19" r="1.1" fill="#7c6af7" opacity="0.5"/>
  <rect x="0" y="165" width="480" height="35" fill="#0a1422"/>
  <rect x="0" y="163" width="480" height="2.5" fill="#00d4aa" opacity="0.12"/>
  <rect x="55" y="72" width="185" height="93" fill="#0f1c30"/>
  <rect x="55" y="70" width="185" height="4" fill="#00d4aa" opacity="0.45"/>
  <rect x="63" y="76" width="7" height="89" fill="#192640"/><rect x="82" y="76" width="7" height="89" fill="#192640"/>
  <rect x="101" y="76" width="7" height="89" fill="#192640"/><rect x="120" y="76" width="7" height="89" fill="#192640"/>
  <rect x="139" y="76" width="7" height="89" fill="#192640"/><rect x="158" y="76" width="7" height="89" fill="#192640"/>
  <rect x="177" y="76" width="7" height="89" fill="#192640"/><rect x="196" y="76" width="7" height="89" fill="#192640"/>
  <rect x="215" y="76" width="7" height="89" fill="#192640"/>
  <rect x="68" y="88" width="9" height="12" rx="2" fill="#00d4aa" opacity="0.35"/>
  <rect x="88" y="88" width="9" height="12" rx="2" fill="#7c6af7" opacity="0.4"/>
  <rect x="108" y="88" width="9" height="12" rx="2" fill="#00d4aa" opacity="0.28"/>
  <rect x="128" y="88" width="9" height="12" rx="2" fill="#fff" opacity="0.1"/>
  <rect x="148" y="88" width="9" height="12" rx="2" fill="#00d4aa" opacity="0.32"/>
  <rect x="168" y="88" width="9" height="12" rx="2" fill="#7c6af7" opacity="0.3"/>
  <rect x="188" y="88" width="9" height="12" rx="2" fill="#00d4aa" opacity="0.2"/>
  <rect x="208" y="88" width="9" height="12" rx="2" fill="#fff" opacity="0.09"/>
  <rect x="68" y="108" width="9" height="12" rx="2" fill="#fff" opacity="0.09"/>
  <rect x="88" y="108" width="9" height="12" rx="2" fill="#00d4aa" opacity="0.25"/>
  <rect x="108" y="108" width="9" height="12" rx="2" fill="#7c6af7" opacity="0.32"/>
  <rect x="128" y="108" width="9" height="12" rx="2" fill="#00d4aa" opacity="0.28"/>
  <rect x="148" y="108" width="9" height="12" rx="2" fill="#fff" opacity="0.1"/>
  <rect x="168" y="108" width="9" height="12" rx="2" fill="#00d4aa" opacity="0.22"/>
  <rect x="188" y="108" width="9" height="12" rx="2" fill="#7c6af7" opacity="0.28"/>
  <rect x="208" y="108" width="9" height="12" rx="2" fill="#00d4aa" opacity="0.18"/>
  <rect x="68" y="128" width="9" height="12" rx="2" fill="#00d4aa" opacity="0.2"/>
  <rect x="88" y="128" width="9" height="12" rx="2" fill="#fff" opacity="0.09"/>
  <rect x="108" y="128" width="9" height="12" rx="2" fill="#00d4aa" opacity="0.28"/>
  <rect x="128" y="128" width="9" height="12" rx="2" fill="#7c6af7" opacity="0.22"/>
  <rect x="148" y="128" width="9" height="12" rx="2" fill="#fff" opacity="0.1"/>
  <rect x="168" y="128" width="9" height="12" rx="2" fill="#00d4aa" opacity="0.18"/>
  <rect x="188" y="128" width="9" height="12" rx="2" fill="#7c6af7" opacity="0.28"/>
  <rect x="208" y="128" width="9" height="12" rx="2" fill="#00d4aa" opacity="0.22"/>
  <rect x="130" y="147" width="35" height="18" rx="2" fill="#0d1526"/>
  <rect x="132" y="149" width="31" height="16" rx="2" fill="#192640"/>
  <circle cx="153" cy="158" r="1.5" fill="#00d4aa" opacity="0.5"/>
  <polygon points="147,50 55,72 240,72" fill="#0d1526"/>
  <polygon points="147,50 55,72 240,72" fill="none" stroke="#00d4aa" stroke-width="0.8" opacity="0.35"/>
  <rect x="138" y="43" width="18" height="9" fill="#0f1c30"/>
  <rect x="144" y="36" width="6" height="9" fill="#0f1c30"/>
  <rect x="146" y="28" width="2" height="9" fill="#00d4aa" opacity="0.65"/>
  <polygon points="147.5,28 157,32 147.5,36" fill="#00d4aa" opacity="0.75"/>
  <text x="147" y="68" text-anchor="middle" font-family="monospace" font-size="5.5" font-weight="bold" fill="#00d4aa" opacity="0.65">CVR COLLEGE OF ENGINEERING</text>
  <rect x="295" y="86" width="68" height="64" rx="15" fill="url(#tg)"/>
  <rect x="303" y="93" width="52" height="38" rx="7" fill="#070d1a"/>
  <rect x="311" y="102" width="11" height="7" rx="3" fill="#00d4aa"/>
  <rect x="333" y="102" width="11" height="7" rx="3" fill="#00d4aa"/>
  <circle cx="316.5" cy="106" r="2" fill="#070d1a"/>
  <circle cx="338.5" cy="106" r="2" fill="#070d1a"/>
  <path d="M311 122 Q329 130 347 122" stroke="#00d4aa" stroke-width="2.2" fill="none" stroke-linecap="round"/>
  <rect x="329" y="75" width="3.5" height="12" rx="2" fill="#00d4aa" opacity="0.75"/>
  <circle cx="330" cy="73" r="4.5" fill="none" stroke="#00d4aa" stroke-width="1.2" opacity="0.65"/>
  <circle cx="330" cy="73" r="2" fill="#00d4aa"/>
  <rect x="271" y="102" width="25" height="9" rx="4.5" fill="url(#tg)"/>
  <rect x="362" y="102" width="25" height="9" rx="4.5" fill="url(#tg)"/>
  <circle cx="269" cy="106" r="5.5" fill="url(#tg)"/>
  <circle cx="389" cy="106" r="5.5" fill="url(#tg)"/>
  <rect x="306" y="149" width="13" height="18" rx="4.5" fill="url(#tg)"/>
  <rect x="339" y="149" width="13" height="18" rx="4.5" fill="url(#tg)"/>
  <rect x="302" y="163" width="19" height="7" rx="3.5" fill="#0099aa"/>
  <rect x="337" y="163" width="19" height="7" rx="3.5" fill="#0099aa"/>
  <ellipse cx="329" cy="171" rx="38" ry="5" fill="#00d4aa" opacity="0.1"/>
  <rect x="378" y="52" width="72" height="26" rx="7" fill="url(#vg)" opacity="0.9"/>
  <polygon points="383,78 391,78 386,86" fill="#4f3fbc" opacity="0.9"/>
  <text x="414" y="65" text-anchor="middle" font-family="monospace" font-size="7" fill="#fff" font-weight="bold">Hello! Ask me</text>
  <text x="414" y="73" text-anchor="middle" font-family="monospace" font-size="6" fill="rgba(255,255,255,0.7)">anything about CVR</text>
  <rect x="18" y="48" width="66" height="26" rx="7" fill="#0f1c30" stroke="#00d4aa" stroke-width="0.7" opacity="0.85"/>
  <polygon points="52,74 60,74 56,82" fill="#0f1c30"/>
  <text x="51" y="61" text-anchor="middle" font-family="monospace" font-size="6" fill="#00d4aa">Fees? Hostel?</text>
  <text x="51" y="69" text-anchor="middle" font-family="monospace" font-size="6" fill="#7a90b0">Placements?</text>
  <circle cx="261" cy="48" r="3.5" fill="#7c6af7" opacity="0.55"/>
  <circle cx="251" cy="63" r="2.5" fill="#00d4aa" opacity="0.45"/>
  <circle cx="272" cy="65" r="2" fill="#7c6af7" opacity="0.38"/>
</svg>"""

HOME_SVG = """<svg viewBox="0 0 660 64" xmlns="http://www.w3.org/2000/svg" style="width:100%;display:block;">
  <defs>
    <linearGradient id="hbg" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#0d1526"/><stop offset="100%" stop-color="#111e35"/></linearGradient>
    <linearGradient id="htl" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#00d4aa"/><stop offset="100%" stop-color="#0099aa"/></linearGradient>
  </defs>
  <rect width="660" height="64" fill="url(#hbg)"/>
  <line x1="0" y1="32" x2="90" y2="32" stroke="#00d4aa" stroke-width="0.5" opacity="0.18"/>
  <line x1="570" y1="32" x2="660" y2="32" stroke="#00d4aa" stroke-width="0.5" opacity="0.18"/>
  <circle cx="90" cy="32" r="1.5" fill="#00d4aa" opacity="0.28"/>
  <circle cx="570" cy="32" r="1.5" fill="#00d4aa" opacity="0.28"/>
  <rect x="108" y="16" width="48" height="38" fill="#192640"/>
  <rect x="113" y="22" width="8" height="9" rx="1" fill="#00d4aa" opacity="0.28"/>
  <rect x="125" y="22" width="8" height="9" rx="1" fill="#7c6af7" opacity="0.28"/>
  <rect x="137" y="22" width="8" height="9" rx="1" fill="#00d4aa" opacity="0.2"/>
  <rect x="113" y="35" width="8" height="9" rx="1" fill="#7c6af7" opacity="0.22"/>
  <rect x="125" y="35" width="8" height="9" rx="1" fill="#00d4aa" opacity="0.28"/>
  <rect x="120" y="49" width="16" height="5" rx="1" fill="#0d1526"/>
  <polygon points="132,10 108,16 156,16" fill="#111e35"/>
  <rect x="130" y="5" width="4" height="6" fill="#111e35"/>
  <rect x="131" y="2" width="2" height="4" fill="#00d4aa" opacity="0.55"/>
  <text x="330" y="26" text-anchor="middle" font-family="monospace" font-size="10" font-weight="bold" fill="#00d4aa" letter-spacing="3">CVR COLLEGE OF ENGINEERING</text>
  <text x="330" y="42" text-anchor="middle" font-family="monospace" font-size="7.5" fill="#7a90b0" letter-spacing="2">Ibrahimpatnam · Hyderabad · Est. 2001 · NAAC A</text>
  <rect x="215" y="46" width="230" height="1.5" rx="1" fill="url(#htl)" opacity="0.4"/>
  <rect x="506" y="18" width="28" height="30" rx="7" fill="url(#htl)" opacity="0.8"/>
  <rect x="510" y="22" width="20" height="15" rx="3" fill="#070d1a"/>
  <rect x="513" y="26" width="5" height="4" rx="1.5" fill="#00d4aa" opacity="0.85"/>
  <rect x="522" y="26" width="5" height="4" rx="1.5" fill="#00d4aa" opacity="0.85"/>
  <path d="M513 36 Q520 39.5 527 36" stroke="#00d4aa" stroke-width="1.3" fill="none" stroke-linecap="round"/>
  <rect x="503" y="26" width="4" height="9" rx="2" fill="url(#htl)" opacity="0.65"/>
  <rect x="537" y="26" width="4" height="9" rx="2" fill="url(#htl)" opacity="0.65"/>
  <rect x="511" y="47" width="7" height="9" rx="3" fill="url(#htl)" opacity="0.65"/>
  <rect x="522" y="47" width="7" height="9" rx="3" fill="url(#htl)" opacity="0.65"/>
  <rect x="519" y="12" width="2.5" height="7" rx="1" fill="#00d4aa" opacity="0.65"/>
  <circle cx="520" cy="10" r="3" fill="none" stroke="#00d4aa" stroke-width="1" opacity="0.55"/>
  <circle cx="520" cy="10" r="1.2" fill="#00d4aa"/>
  <rect x="0" y="62" width="660" height="2" fill="url(#htl)" opacity="0.15"/>
</svg>"""

CHAT_SVG = """<svg viewBox="0 0 660 44" xmlns="http://www.w3.org/2000/svg" style="width:100%;display:block;">
  <rect width="660" height="44" fill="#0d1526"/>
  <line x1="0" y1="22" x2="130" y2="22" stroke="#00d4aa" stroke-width="0.5" opacity="0.13"/>
  <line x1="530" y1="22" x2="660" y2="22" stroke="#00d4aa" stroke-width="0.5" opacity="0.13"/>
  <circle cx="130" cy="22" r="1.5" fill="#00d4aa" opacity="0.22"/>
  <circle cx="530" cy="22" r="1.5" fill="#00d4aa" opacity="0.22"/>
  <rect x="308" y="8" width="28" height="26" rx="7" fill="rgba(0,212,170,0.12)" stroke="#00d4aa" stroke-width="0.7" opacity="0.55"/>
  <rect x="311" y="12" width="22" height="14" rx="3" fill="#070d1a"/>
  <rect x="314" y="15" width="5" height="4" rx="1.5" fill="#00d4aa" opacity="0.8"/>
  <rect x="324" y="15" width="5" height="4" rx="1.5" fill="#00d4aa" opacity="0.8"/>
  <path d="M314 23 Q322 27 330 23" stroke="#00d4aa" stroke-width="1.2" fill="none" stroke-linecap="round"/>
  <circle cx="258" cy="17" r="2" fill="#7c6af7" opacity="0.38"/>
  <circle cx="274" cy="27" r="2" fill="#00d4aa" opacity="0.32"/>
  <circle cx="290" cy="15" r="1.5" fill="#7c6af7" opacity="0.28"/>
  <circle cx="402" cy="19" r="2" fill="#00d4aa" opacity="0.38"/>
  <circle cx="386" cy="28" r="2" fill="#7c6af7" opacity="0.32"/>
  <circle cx="372" cy="14" r="1.5" fill="#00d4aa" opacity="0.28"/>
  <rect x="0" y="42" width="660" height="2" fill="#00d4aa" opacity="0.07"/>
</svg>"""

# ── Helpers ──
def top_strip():
    st.markdown("""
    <div class="top-strip">
      <div class="tbrand">
        <div class="bico">CV</div>
        <div><div class="bname">CVR AI Assistant</div><div class="btag">Campus Intelligence · CVRCE</div></div>
      </div>
      <div class="opill"><div class="odot"></div>Online</div>
    </div>""", unsafe_allow_html=True)

def page_hdr(title, sub="", back=False):
    user = st.session_state.user
    init  = user["full_name"][0].upper() if user else "U"
    uname = user["full_name"] if user else ""
    back_h = "<span style='color:var(--text3);font-size:0.85rem;margin-right:0.2rem;'>◀</span>" if back else ""
    st.markdown(f"""
    <div class="hdr">
      {back_h}
      <div class="bico" style="width:32px;height:32px;border-radius:8px;font-size:11px;">CV</div>
      <div>
        <div style="font-family:'Syne',sans-serif;font-size:0.9rem;font-weight:700;">{title}</div>
        <div style="font-size:0.67rem;color:var(--text3);">{sub}</div>
      </div>
      <div class="hdr-r">
        <div class="upill"><div class="uav">{init}</div>{uname}</div>
      </div>
    </div>""", unsafe_allow_html=True)

def render_msg(role, text, ts=""):
    user = st.session_state.user
    av = (user["full_name"][0].upper() if user else "U") if role == "user" else "AI"
    st.markdown(f"""
    <div class="mr {role}">
      <div class="mav">{av}</div>
      <div><div class="bbl">{text}</div><div class="mts">{ts}</div></div>
    </div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
# LANDING
# ══════════════════════════════════════════════════════════════════
if st.session_state.page == "landing":
    st.markdown("<div class='shell'><div class='pi'>", unsafe_allow_html=True)
    top_strip()
    st.markdown("""
    <div class="hero">
      <div class="hbadge"><span class="hlive"></span>AI Powered · NAAC A Grade</div>
      <h1 class="htitle">Smart Campus<br><span class="hteal">AI Assistant</span></h1>
      <p class="hsub">Instant answers on admissions, fees, placements, hostel &amp; more — from CVR's own knowledge base.</p>
    </div>""", unsafe_allow_html=True)
    st.markdown("<div class='illus-wrap' style='max-width:500px;margin:0 auto 1.25rem;'>", unsafe_allow_html=True)
    st.markdown(LANDING_SVG, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("<div class='awrap'>", unsafe_allow_html=True)
    st.markdown("<div class='acard'>", unsafe_allow_html=True)
    st.markdown("<div style='font-size:0.68rem;color:var(--text3);text-align:center;margin-bottom:1rem;letter-spacing:0.05em;text-transform:uppercase;font-weight:600;'>Get Started</div>", unsafe_allow_html=True)
    st.markdown("<div class='bp'>", unsafe_allow_html=True)
    if st.button("🔐  Sign in"):
        go("login")
    st.markdown("</div><div class='divl'>or</div><div class='bg'>", unsafe_allow_html=True)
    if st.button("✏️  Create account"):
        go("signup")
    st.markdown("</div></div>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;font-size:0.7rem;color:var(--text3);margin-top:0.9rem;'>Admissions · Fees · Placements · Hostel · Faculty</p>", unsafe_allow_html=True)
    st.markdown("</div></div></div>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
# LOGIN
# ══════════════════════════════════════════════════════════════════
elif st.session_state.page == "login":
    st.markdown("<div class='shell'><div class='pi'>", unsafe_allow_html=True)
    top_strip()
    st.markdown("""
    <div style="max-width:400px;margin:1.75rem auto 0;padding:0 1rem;">
      <div style="text-align:center;margin-bottom:1.25rem;">
        <div class="bico" style="width:50px;height:50px;border-radius:13px;font-size:17px;margin:0 auto 0.8rem;">CV</div>
        <h2 style="font-family:'Syne',sans-serif;font-size:1.5rem;font-weight:800;letter-spacing:-0.02em;margin:0 0 0.2rem;">Welcome back</h2>
        <p style="font-size:0.82rem;color:var(--text2);">Sign in to your CVR account</p>
      </div>""", unsafe_allow_html=True)
    st.markdown("<div class='acard'>", unsafe_allow_html=True)
    email    = st.text_input("Email address", placeholder="you@cvr.ac.in",      key="li_e")
    password = st.text_input("Password",      placeholder="Enter your password", type="password", key="li_p")
    st.markdown("<div class='bp' style='margin-top:0.4rem;'>", unsafe_allow_html=True)
    if st.button("Sign in →"):
        if email and password:
            st.session_state.user = {"email": email, "full_name": email.split("@")[0].capitalize()}
            go("home")
        else:
            st.markdown("<div class='al ae'>Please fill in all fields.</div>", unsafe_allow_html=True)
    st.markdown("</div><div class='divl'>no account?</div><div class='bg'>", unsafe_allow_html=True)
    if st.button("Create account"):
        go("signup")
    st.markdown("</div></div>", unsafe_allow_html=True)
    st.markdown("<div class='bback' style='margin-top:0.6rem;'>", unsafe_allow_html=True)
    if st.button("← Back", key="li_bk"):
        go("landing")
    st.markdown("</div></div></div></div>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
# SIGNUP
# ══════════════════════════════════════════════════════════════════
elif st.session_state.page == "signup":
    st.markdown("<div class='shell'><div class='pi'>", unsafe_allow_html=True)
    top_strip()
    st.markdown("""
    <div style="max-width:400px;margin:1.75rem auto 0;padding:0 1rem;">
      <div style="text-align:center;margin-bottom:1.25rem;">
        <div class="bico" style="width:50px;height:50px;border-radius:13px;font-size:17px;margin:0 auto 0.8rem;">CV</div>
        <h2 style="font-family:'Syne',sans-serif;font-size:1.5rem;font-weight:800;letter-spacing:-0.02em;margin:0 0 0.2rem;">Create account</h2>
        <p style="font-size:0.82rem;color:var(--text2);">Join CVR AI Assistant</p>
      </div>""", unsafe_allow_html=True)
    st.markdown("<div class='acard'>", unsafe_allow_html=True)
    name     = st.text_input("Full Name",     placeholder="Your full name",           key="su_n")
    email    = st.text_input("Email address", placeholder="you@cvr.ac.in",            key="su_e")
    password = st.text_input("Password",      placeholder="Create a strong password",  type="password", key="su_p")
    st.markdown("<div class='bp' style='margin-top:0.4rem;'>", unsafe_allow_html=True)
    if st.button("Create account →"):
        if name and email and password:
            st.markdown("<div class='al ao'>Account created! Signing you in…</div>", unsafe_allow_html=True)
            st.session_state.user = {"email": email, "full_name": name}
            go("home")
        else:
            st.markdown("<div class='al ae'>Please fill in all fields.</div>", unsafe_allow_html=True)
    st.markdown("</div><div class='divl'>have an account?</div><div class='bg'>", unsafe_allow_html=True)
    if st.button("Sign in"):
        go("login")
    st.markdown("</div></div>", unsafe_allow_html=True)
    st.markdown("<div class='bback' style='margin-top:0.6rem;'>", unsafe_allow_html=True)
    if st.button("← Back", key="su_bk"):
        go("landing")
    st.markdown("</div></div></div></div>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
# HOME
# ══════════════════════════════════════════════════════════════════
elif st.session_state.page == "home":
    user  = st.session_state.user
    name  = user["full_name"]
    today = datetime.now().strftime("%A, %d %B %Y")
    init  = name[0].upper()
    st.markdown("<div class='shell'><div class='pi'>", unsafe_allow_html=True)
    st.markdown(f"""
    <div class="hdr">
      <div class="bico" style="width:32px;height:32px;border-radius:8px;font-size:11px;">CV</div>
      <div><div style="font-family:'Syne',sans-serif;font-size:0.9rem;font-weight:700;">CVR AI Assistant</div>
        <div style="font-size:0.67rem;color:var(--text3);">Campus Intelligence</div></div>
      <div class="hdr-r"><div class="upill"><div class="uav">{init}</div>{name}</div></div>
    </div>""", unsafe_allow_html=True)
    st.markdown(HOME_SVG, unsafe_allow_html=True)
    st.markdown(f"""
    <div class="gbnd">
      <h2 style="font-family:'Syne',sans-serif;font-size:1.42rem;font-weight:800;letter-spacing:-0.02em;margin:0 0 0.18rem;">
        Good day, <span style="color:var(--teal);">{name}</span> 👋
      </h2>
      <div style="font-size:0.72rem;color:var(--text3);">{today}</div>
      <div style="font-size:0.68rem;color:var(--text3);text-transform:uppercase;letter-spacing:0.08em;font-weight:600;margin:0.9rem 0 0.45rem;">You can ask about</div>
      <div class="cg">
        <div class="tc">💰 Fees</div><div class="tc">💼 Placements</div><div class="tc">🏠 Hostel</div>
        <div class="tc">📋 Admissions</div><div class="tc">🏫 Departments</div><div class="tc">📚 Academics</div>
      </div>
    </div>
    <div style="max-width:660px;margin:0 auto;padding:0 1.25rem 1.25rem;">
    <div class="ac"><div class="ai" style="background:var(--teal-dim);">💬</div>
      <div><div class="at">Open Chatbot</div><div class="ad">Ask anything about CVR College</div></div>
      <div class="aa">›</div></div>""", unsafe_allow_html=True)
    st.markdown("<div class='bp'>", unsafe_allow_html=True)
    if st.button("💬  Open Chatbot"):
        go("chatbot")
    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("""<div class="ac" style="margin-top:0.5rem;">
      <div class="ai" style="background:var(--violet-dim);">📜</div>
      <div><div class="at">Chat History</div><div class="ad">Review past conversations</div></div>
      <div class="aa">›</div></div>""", unsafe_allow_html=True)
    st.markdown("<div class='bg'>", unsafe_allow_html=True)
    if st.button("📜  Chat History"):
        go("history")
    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("""<div class="ac" style="margin-top:0.5rem;border-color:rgba(248,113,113,0.15);">
      <div class="ai" style="background:rgba(248,113,113,0.1);">🚪</div>
      <div><div class="at" style="color:#f87171;">Sign out</div><div class="ad">End your session</div></div>
      <div class="aa">›</div></div>""", unsafe_allow_html=True)
    st.markdown("<div class='bd'>", unsafe_allow_html=True)
    if st.button("🚪  Sign out"):
        st.session_state.user = None
        st.session_state.messages = []
        go("landing")
    st.markdown("</div></div></div></div>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
# CHATBOT
# ══════════════════════════════════════════════════════════════════
elif st.session_state.page == "chatbot":
    user = st.session_state.user
    st.markdown("<div class='shell'><div class='pi'>", unsafe_allow_html=True)
    page_hdr("CVR Assistant", "Ask anything about campus", back=True)
    st.markdown(CHAT_SVG, unsafe_allow_html=True)
    st.markdown("<div class='msgs'>", unsafe_allow_html=True)
    if not st.session_state.messages:
        st.markdown("""
        <div class="ec">
          <svg width="52" height="52" viewBox="0 0 52 52" fill="none" xmlns="http://www.w3.org/2000/svg">
            <rect width="52" height="52" rx="15" fill="rgba(0,212,170,0.1)"/>
            <rect x="13" y="13" width="26" height="18" rx="5" fill="none" stroke="#00d4aa" stroke-width="1.4" opacity="0.55"/>
            <rect x="17" y="18" width="5" height="4" rx="1.5" fill="#00d4aa" opacity="0.7"/>
            <rect x="26" y="18" width="5" height="4" rx="1.5" fill="#00d4aa" opacity="0.7"/>
            <path d="M17 27 Q26 31 35 27" stroke="#00d4aa" stroke-width="1.4" fill="none" stroke-linecap="round"/>
            <line x1="26" y1="31" x2="26" y2="37" stroke="#00d4aa" stroke-width="1.4" opacity="0.45"/>
            <rect x="20" y="37" width="12" height="3" rx="1.5" fill="#00d4aa" opacity="0.3"/>
          </svg>
          <p style="font-size:0.87rem;font-weight:600;color:var(--text2);margin-top:0.6rem;">Start a conversation</p>
          <p style="font-size:0.76rem;">Ask anything about CVR College</p>
        </div>""", unsafe_allow_html=True)
    else:
        for msg in st.session_state.messages:
            render_msg(msg["role"], msg["text"], msg.get("ts", ""))
    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("""<div class="qbar">
      <span class="qc">Fees</span><span class="qc">Placements</span><span class="qc">Hostel</span>
      <span class="qc">Admissions</span><span class="qc">Faculty</span><span class="qc">Departments</span>
    </div>""", unsafe_allow_html=True)
    st.markdown("<div class='iz'>", unsafe_allow_html=True)
    user_input = st.text_input("", placeholder="Ask anything about CVR…", key="ci", label_visibility="collapsed")
    c1, c2, c3, c4 = st.columns([3.5, 1, 1, 0.8])
    with c1:
        st.markdown("<div class='bsend'>", unsafe_allow_html=True)
        if st.button("✈  Send"):
            if user_input.strip():
                ts = now_str()
                st.session_state.messages.append({"role":"user","text":user_input,"ts":ts})
                answer = get_answer(user_input)
                st.session_state.messages.append({"role":"bot","text":answer,"ts":now_str()})
                st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)
    with c2:
        st.markdown("<div class='bs'>", unsafe_allow_html=True)
        if st.button("Fees"):
            ts = now_str()
            st.session_state.messages.append({"role":"user","text":"What is the fee structure?","ts":ts})
            st.session_state.messages.append({"role":"bot","text":get_answer("fee structure"),"ts":now_str()})
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)
    with c3:
        st.markdown("<div class='bs'>", unsafe_allow_html=True)
        if st.button("Jobs"):
            ts = now_str()
            st.session_state.messages.append({"role":"user","text":"Tell me about placements","ts":ts})
            st.session_state.messages.append({"role":"bot","text":get_answer("placement"),"ts":now_str()})
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)
    with c4:
        st.markdown("<div class='bs'>", unsafe_allow_html=True)
        if st.button("🗑️"):
            st.session_state.messages = []
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("<div style='padding:0.5rem 1.25rem 0.9rem;background:var(--bg2);'><div class='bback'>", unsafe_allow_html=True)
    if st.button("← Back to Home"):
        go("home")
    st.markdown("</div></div></div></div>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════
# HISTORY
# ══════════════════════════════════════════════════════════════════
elif st.session_state.page == "history":
    msgs  = st.session_state.messages
    count = len(msgs)
    user  = st.session_state.user
    init  = user["full_name"][0].upper() if user else "U"
    uname = user["full_name"] if user else ""
    st.markdown("<div class='shell'><div class='pi'>", unsafe_allow_html=True)
    st.markdown(f"""
    <div class="hdr">
      <div class="bico" style="width:32px;height:32px;border-radius:8px;font-size:11px;">CV</div>
      <div><div style="font-family:'Syne',sans-serif;font-size:0.9rem;font-weight:700;">Chat History</div>
        <div style="font-size:0.67rem;color:var(--text3);">{count} message{"s" if count!=1 else ""}</div></div>
      <div class="hdr-r"><div class="upill"><div class="uav">{init}</div>{uname}</div></div>
    </div>""", unsafe_allow_html=True)
    st.markdown("<div style='padding:1rem 1.25rem;max-width:760px;margin:0 auto;'>", unsafe_allow_html=True)
    if not msgs:
        st.markdown("""<div style="text-align:center;padding:3.5rem 2rem;color:var(--text3);">
          <div style="font-size:2.2rem;margin-bottom:0.65rem;opacity:0.22;">📜</div>
          <p style="font-size:0.85rem;">No history yet — start a conversation first.</p>
        </div>""", unsafe_allow_html=True)
    else:
        for msg in msgs:
            label = "You" if msg["role"] == "user" else "Bot"
            ts_bit = f"<span style='font-size:0.62rem;color:var(--text3);margin-left:0.45rem;'>{msg.get('ts','')}</span>" if msg.get('ts') else ""
            st.markdown(f"""<div class="hl">
              <span class="hr {msg['role']}">{label}</span>
              <div><span class="ht">{msg['text']}</span>{ts_bit}</div>
            </div>""", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("<div style='padding:0 1.25rem 1.25rem;max-width:760px;margin:0 auto;'>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("<div class='bback'>", unsafe_allow_html=True)
        if st.button("← Back to Home"):
            go("home")
        st.markdown("</div>", unsafe_allow_html=True)
    with c2:
        st.markdown("<div class='bd'>", unsafe_allow_html=True)
        if st.button("🗑️  Clear History"):
            st.session_state.messages = []
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("</div></div></div>", unsafe_allow_html=True)