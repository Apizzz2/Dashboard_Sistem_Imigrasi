import streamlit as st


THEME_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Playfair+Display:wght@700&display=swap');

:root {
    --deep-ocean:   #0a1628;
    --midnight:     #0d2144;
    --navy:         #1a3a6b;
    --sapphire:     #1e5fa8;
    --azure:        #2d7dd2;
    --sky:          #56a0e0;
    --mist:         #a8cef0;
    --foam:         #d6eaf8;
    --white:        #f0f8ff;
    --gold:         #f4c430;
    --success:      #27ae60;
    --danger:       #e74c3c;
    --warning:      #f39c12;
}

/* Reset & base */
html, body,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"],
section[data-testid="stMain"] > div:first-child {
    background-color: var(--deep-ocean) !important;
    color: var(--white) !important;
    font-family: 'Inter', sans-serif !important;
    padding-top: 0 !important;
    margin-top: 0 !important;
}

[data-testid="stSidebar"]        { display: none !important; }
[data-testid="collapsedControl"] { display: none !important; }
[data-testid="stHeader"]         { display: none !important; background: none !important; height: 0 !important; min-height: 0 !important; }
[data-testid="stToolbar"]        { display: none !important; height: 0 !important; }
[data-testid="stDecoration"]     { display: none !important; height: 0 !important; }
[data-testid="stStatusWidget"]   { display: none !important; }
[data-testid="stAppViewBlockContainer"] { padding-top: 0 !important; }

/* Kill ALL top spacing */
.block-container {
    padding: 0 !important;
    margin: 0 !important;
    max-width: 100% !important;
}
.stMainBlockContainer,
.stMainBlockContainer > div,
.stMainBlockContainer > div > div {
    padding-top: 0 !important;
    margin-top: 0 !important;
}
.main .block-container { padding-top: 0 !important; }
section[data-testid="stMain"]         { padding: 0 !important; margin: 0 !important; }
section[data-testid="stMain"] > div   { padding-top: 0 !important; margin-top: 0 !important; }
[data-testid="stMainBlockContainer"] > div:first-child > div:first-child {
    padding-top: 0 !important;
    margin-top: 0 !important;
}
.st-emotion-cache-z5fcl4  { padding-top: 0 !important; }
.st-emotion-cache-1jicfl2 { padding-top: 0 !important; }
.st-emotion-cache-13ln4jf { padding-top: 0 !important; }
.st-emotion-cache-uf99v8  { padding-top: 0 !important; }
div[class*="st-emotion-cache"] { padding-top: 0 !important; margin-top: 0 !important; }
[data-testid="stMain"] > div > div[style*="padding"] {
    padding-top: 0 !important;
}

/* ================================================================
   WELCOME PAGE
   ================================================================ */
.welcome-wrap {
    background: linear-gradient(160deg, #050e1f 0%, #0a1628 35%, #0d2144 65%, #1a3a6b 100%);
    display: flex;
    flex-direction: column;
    align-items: center;
    padding: 4rem 2rem 3rem;
    text-align: center;
    position: relative;
    overflow: hidden;
}
.orb-1 {
    position: absolute;
    width: 700px; height: 700px;
    background: radial-gradient(circle, rgba(45,125,210,0.12) 0%, transparent 65%);
    top: -200px; right: -200px;
    border-radius: 50%;
    pointer-events: none;
}
.orb-2 {
    position: absolute;
    width: 500px; height: 500px;
    background: radial-gradient(circle, rgba(86,160,224,0.08) 0%, transparent 65%);
    bottom: -100px; left: -100px;
    border-radius: 50%;
    pointer-events: none;
}
.badge {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    background: rgba(45,125,210,0.18);
    border: 1px solid rgba(86,160,224,0.35);
    color: var(--mist);
    padding: 0.4rem 1.2rem;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 2rem;
    position: relative; z-index: 1;
}
.welcome-title {
    font-family: 'Playfair Display', serif;
    font-size: clamp(2.4rem, 5vw, 4rem);
    font-weight: 700;
    color: var(--white);
    line-height: 1.12;
    margin-bottom: 0.4rem;
    position: relative; z-index: 1;
}
.welcome-title .accent { color: var(--sky); }
.divider-line {
    width: 72px; height: 3px;
    background: linear-gradient(90deg, var(--azure), var(--sky));
    margin: 1.2rem auto;
    border-radius: 2px;
    position: relative; z-index: 1;
}
.welcome-sub {
    font-size: 1.05rem;
    color: var(--mist);
    margin-bottom: 0.3rem;
    font-weight: 400;
    position: relative; z-index: 1;
}
.welcome-org {
    font-size: 0.9rem;
    color: var(--sky);
    font-weight: 500;
    margin-bottom: 2.8rem;
    position: relative; z-index: 1;
}
.stat-grid {
    display: flex;
    gap: 1.5rem;
    justify-content: center;
    flex-wrap: wrap;
    margin-bottom: 3rem;
    position: relative; z-index: 1;
}
.stat-tile {
    background: rgba(13,33,68,0.7);
    border: 1px solid rgba(86,160,224,0.2);
    border-radius: 14px;
    padding: 1.2rem 2rem;
    min-width: 130px;
    text-align: center;
    backdrop-filter: blur(12px);
}
.stat-tile .st-num {
    font-size: 2.2rem;
    font-weight: 700;
    color: var(--sky);
    display: block;
    line-height: 1;
    margin-bottom: 0.3rem;
}
.stat-tile .st-lbl {
    font-size: 0.72rem;
    color: var(--mist);
    text-transform: uppercase;
    letter-spacing: 0.08em;
    font-weight: 500;
}
.method-pills {
    display: flex;
    gap: 0.8rem;
    justify-content: center;
    flex-wrap: wrap;
    margin-bottom: 3rem;
    position: relative; z-index: 1;
}
.pill {
    background: rgba(45,125,210,0.15);
    border: 1px solid rgba(86,160,224,0.25);
    border-radius: 999px;
    padding: 0.4rem 1rem;
    font-size: 0.8rem;
    color: var(--mist);
    font-weight: 500;
}

/* ================================================================
   PAGE WRAPPER
   ================================================================ */
.page-bg {
    background: linear-gradient(180deg, #070f1e 0%, var(--deep-ocean) 30%, var(--midnight) 100%);
}
.content {
    padding: 1.8rem 2.5rem;
    max-width: 1380px;
    margin: 0 auto;
}

/* ================================================================
   SECTION HEADINGS
   ================================================================ */
.sec-head {
    font-size: 1rem;
    font-weight: 600;
    color: var(--white);
    margin: 1.5rem 0 0.3rem 0;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}
.sec-head::after {
    content: '';
    flex: 1;
    height: 1px;
    background: rgba(86,160,224,0.15);
    margin-left: 0.5rem;
}

/* ================================================================
   UPLOAD ZONE
   ================================================================ */
.upload-zone {
    background: linear-gradient(135deg, rgba(13,40,85,0.85) 0%, rgba(8,20,50,0.9) 100%);
    border: 2px dashed rgba(86,160,224,0.5);
    border-radius: 20px;
    padding: 2.8rem 2rem 2rem;
    text-align: center;
    margin: 1rem 0 0.8rem;
    position: relative;
    overflow: hidden;
}
.upload-zone::before {
    content: '';
    position: absolute;
    width: 300px; height: 300px;
    background: radial-gradient(circle, rgba(45,125,210,0.1) 0%, transparent 65%);
    top: -80px; right: -60px;
    border-radius: 50%;
    pointer-events: none;
}
.upload-zone::after {
    content: '';
    position: absolute;
    width: 200px; height: 200px;
    background: radial-gradient(circle, rgba(86,160,224,0.07) 0%, transparent 65%);
    bottom: -40px; left: -30px;
    border-radius: 50%;
    pointer-events: none;
}
.upload-zone .uz-visual {
    font-size: 4rem;
    margin-bottom: 0.2rem;
    display: block;
    filter: drop-shadow(0 0 16px rgba(86,160,224,0.4));
    position: relative; z-index: 1;
}
.upload-zone .uz-wave {
    font-size: 1.5rem;
    display: block;
    margin-bottom: 0.8rem;
    opacity: 0.5;
    position: relative; z-index: 1;
}
.upload-zone h3 {
    color: var(--white);
    font-size: 1.35rem;
    font-weight: 700;
    margin: 0 0 0.3rem;
    position: relative; z-index: 1;
}
.upload-zone .uz-sub {
    color: var(--mist);
    font-size: 0.9rem;
    margin: 0 0 1.2rem;
    position: relative; z-index: 1;
}
.upload-zone .uz-cols {
    display: flex;
    justify-content: center;
    gap: 0.5rem;
    flex-wrap: wrap;
    margin-bottom: 0.5rem;
    position: relative; z-index: 1;
}
.upload-zone code {
    background: rgba(45,125,210,0.2);
    border: 1px solid rgba(86,160,224,0.3);
    border-radius: 6px;
    padding: 0.2rem 0.6rem;
    font-size: 0.8rem;
    color: #7dc4f5;
    font-family: 'Courier New', monospace;
}

/* File uploader overrides */
[data-testid="stFileUploader"] {
    background: transparent !important;
    border-radius: 8px !important;
    padding: 0 !important;
}
[data-testid="stFileUploader"] label { color: var(--mist) !important; }
[data-testid="stFileUploaderDropzone"] {
    background: rgba(13,40,80,0.5) !important;
    border: 1.5px dashed rgba(86,160,224,0.45) !important;
    border-radius: 10px !important;
    padding: 1rem !important;
}
[data-testid="stFileUploaderDropzone"]:hover {
    border-color: rgba(86,160,224,0.8) !important;
    background: rgba(13,40,80,0.7) !important;
}
[data-testid="stFileUploaderDropzone"] p { color: #a8cef0 !important; font-size:0.9rem !important; }
[data-testid="stFileUploaderDropzone"] small { color: rgba(168,206,240,0.55) !important; font-size:0.78rem !important; }
[data-testid="stFileUploaderDropzone"] button {
    background: linear-gradient(135deg, #2d7dd2, #1e5fa8) !important;
    color: white !important;
    border: none !important;
    border-radius: 7px !important;
    font-weight: 600 !important;
    padding: 0.45rem 1.2rem !important;
    font-size: 0.88rem !important;
    cursor: pointer !important;
}

/* ================================================================
   INFO STRIP
   ================================================================ */
.info-strip {
    background: rgba(13,33,68,0.7);
    border: 1px solid rgba(86,160,224,0.2);
    border-radius: 10px;
    padding: 0.8rem 1.5rem;
    display: flex;
    gap: 1.5rem;
    flex-wrap: wrap;
    align-items: center;
    margin-bottom: 1.5rem;
}
.is-lbl { color: var(--mist); font-size: 0.85rem; }
.is-val  { color: var(--white); font-weight: 600; font-size: 0.9rem; }
.is-sep  { color: rgba(86,160,224,0.4); }
.is-pos  { color: #2ecc71; font-weight: 600; font-size: 0.9rem; }
.is-neg  { color: #e74c3c; font-weight: 600; font-size: 0.9rem; }

/* ================================================================
   MENU CARDS (dashboard)
   ================================================================ */
.menu-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1.2rem;
    margin: 0.8rem 0 1.5rem;
}
.mcard {
    background: linear-gradient(145deg, rgba(26,58,107,0.55), rgba(10,22,40,0.7));
    border: 1px solid rgba(86,160,224,0.22);
    border-radius: 16px;
    padding: 1.8rem 1.6rem 1.4rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    backdrop-filter: blur(10px);
}
.mcard-danger {
    background: linear-gradient(145deg, rgba(100,20,20,0.35), rgba(50,10,10,0.5)) !important;
    border-color: rgba(231,76,60,0.3) !important;
}
.mcard-top { flex: 1; }
.mcard-icon  { font-size: 2.2rem; margin-bottom: 0.6rem; }
.mcard-title { font-size: 1rem; font-weight: 700; color: #f0f8ff; margin-bottom: 0.4rem; }
.mcard-desc  { font-size: 0.82rem; color: #a8cef0; line-height: 1.55; }

/* ================================================================
   METRIC CARDS
   ================================================================ */
.kpi-card {
    background: linear-gradient(145deg, rgba(13,33,68,0.9), rgba(10,22,40,0.9));
    border: 1px solid rgba(86,160,224,0.2);
    border-left: 3px solid var(--azure);
    border-radius: 12px;
    padding: 1.1rem 1.4rem;
}
.kpi-card.green  { border-left-color: var(--success); }
.kpi-card.red    { border-left-color: var(--danger); }
.kpi-card.yellow { border-left-color: var(--warning); }
.kpi-card.gold   { border-left-color: var(--gold); }
.kpi-val   { font-size: 1.6rem; font-weight: 700; color: var(--white); line-height: 1; margin-bottom: 0.3rem; }
.kpi-label { font-size: 0.72rem; color: var(--mist); text-transform: uppercase; letter-spacing: 0.06em; font-weight: 500; }

/* ================================================================
   RECOMMENDATION CARDS
   ================================================================ */
.rekom-card {
    background: rgba(13,33,68,0.7);
    border: 1px solid rgba(86,160,224,0.2);
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
}
.rekom-card.warn  { border-left: 3px solid var(--danger); }
.rekom-card.good  { border-left: 3px solid var(--success); }
.rekom-card h4    { color: var(--white); font-size: 0.95rem; margin: 0 0 0.6rem; }
.rekom-card li    { color: var(--mist); font-size: 0.85rem; margin: 0.3rem 0; }

/* ================================================================
   HORIZONTAL RULE
   ================================================================ */
.hr { border: none; border-top: 1px solid rgba(86,160,224,0.12); margin: 1.5rem 0; }

/* ================================================================
   STREAMLIT OVERRIDES
   ================================================================ */
.stButton > button {
    background: linear-gradient(135deg, #2d7dd2, #1e5fa8) !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    padding: 0.55rem 1.5rem !important;
    letter-spacing: 0.02em !important;
    transition: all 0.25s !important;
    width: 100%;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #56a0e0, #2d7dd2) !important;
    box-shadow: 0 4px 18px rgba(45,125,210,0.45) !important;
    transform: translateY(-1px) !important;
}
[data-testid="metric-container"] {
    background: rgba(13,33,68,0.6) !important;
    border: 1px solid rgba(86,160,224,0.18) !important;
    border-radius: 10px !important;
    padding: 0.8rem 1rem !important;
}
.stDataFrame { border-radius: 8px !important; overflow: hidden; }
h1,h2,h3,h4 { color: var(--white) !important; }
p { color: var(--mist) !important; }
.stMarkdown p { color: var(--mist) !important; }
[data-testid="stSelectbox"] label,
[data-testid="stMultiSelect"] label,
[data-testid="stSlider"] label { color: var(--mist) !important; }
div[data-baseweb="select"] > div {
    background: rgba(13,33,68,0.8) !important;
    border-color: rgba(86,160,224,0.3) !important;
    color: var(--white) !important;
}
.stAlert { border-radius: 8px !important; }
</style>
"""


def inject_styles():
    st.markdown(THEME_CSS, unsafe_allow_html=True)