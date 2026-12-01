import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from datetime import datetime, timedelta
import hashlib
import random
import zlib

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AgriFusion Engine",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700;800;900&family=JetBrains+Mono:wght@400;600&display=swap');

:root {
    --bg:      #f3f7f2;
    --surface: #ffffff;
    --border:  #e2e8e0;
    --navy:    #12351f;
    --blue:    #1f5a34;
    --mid:     #2e8b57;
    --accent:  #84cc16;
    --warn:    #f59e0b;
    --danger:  #ef4444;
    --text:    #1e293b;
    --muted:   #64748b;
}

html, body, [class*="css"] {
    font-family: 'Outfit', sans-serif !important;
    background-color: var(--bg) !important;
    color: var(--text) !important;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #12351f 0%, #1f5a34 55%, #2e8b57 100%) !important;
}
[data-testid="stSidebar"] * { color: #ecfdf0 !important; }

@keyframes fadeInUp { from {opacity:0; transform:translateY(24px);} to {opacity:1; transform:translateY(0);} }
@keyframes pulse-ring {
    0%   { box-shadow: 0 0 0 0 rgba(239,68,68,.45); }
    70%  { box-shadow: 0 0 0 14px rgba(239,68,68,0); }
    100% { box-shadow: 0 0 0 0 rgba(239,68,68,0); }
}
@keyframes float { 0%,100% {transform:translateY(0);} 50% {transform:translateY(-7px);} }
@keyframes countUp { from {opacity:0; transform:scale(.75);} to {opacity:1; transform:scale(1);} }
@keyframes blink-danger { 0%,100% {opacity:1;} 50% {opacity:.4;} }
@keyframes slide-in { from {opacity:0; transform:translateX(-16px);} to {opacity:1; transform:translateX(0);} }

.login-card {
    background: white; border-radius:24px; padding:3rem 2.5rem;
    box-shadow:0 20px 60px rgba(18,53,31,.15), 0 4px 16px rgba(0,0,0,.06);
    max-width:440px; margin:0 auto; animation: fadeInUp .6s ease both;
    border:1px solid var(--border); position:relative; overflow:hidden;
}
.login-card::before {
    content:''; position:absolute; top:0; left:0; right:0; height:4px;
    background: linear-gradient(90deg, var(--accent), var(--mid));
}
.login-logo { text-align:center; margin-bottom:2rem; }
.login-logo .icon { font-size:3.5rem; display:block; margin-bottom:.5rem; animation: float 3s ease-in-out infinite; }
.login-logo h1 { color:var(--navy); font-size:1.9rem; font-weight:900; margin:0; letter-spacing:-.5px; }
.login-logo p  { color:var(--muted); margin:.4rem 0 0; font-size:.9rem; }

.page-title { font-size:2rem; font-weight:900; color:var(--navy); margin-bottom:.2rem; letter-spacing:-.5px; animation: fadeInUp .4s ease both; }
.page-subtitle { font-size:.95rem; color:var(--muted); margin-bottom:1.5rem; animation: fadeInUp .5s ease both; }

.metric-card {
    border-radius:16px; padding:1.4rem 1.6rem; color:white; position:relative; overflow:hidden;
    animation: fadeInUp .5s ease both; transition: transform .2s, box-shadow .2s; cursor:default;
    margin-bottom:.8rem;
}
.metric-card:hover { transform:translateY(-3px); box-shadow:0 12px 32px rgba(0,0,0,.2) !important; }
.metric-card::after { content:''; position:absolute; bottom:-20px; right:-20px; width:80px; height:80px; border-radius:50%; background:rgba(255,255,255,.08); }
.metric-card.teal   { background:linear-gradient(135deg,#10b981,#0891b2); box-shadow:0 6px 20px rgba(16,185,129,.3); }
.metric-card.blue   { background:linear-gradient(135deg,#1f5a34,#2e8b57); box-shadow:0 6px 20px rgba(46,139,87,.3); }
.metric-card.amber  { background:linear-gradient(135deg,#f59e0b,#ef4444); box-shadow:0 6px 20px rgba(245,158,11,.3); }
.metric-card.purple { background:linear-gradient(135deg,#6f42c1,#a855f7); box-shadow:0 6px 20px rgba(111,66,193,.3); }
.metric-card.green  { background:linear-gradient(135deg,#059669,#84cc16); box-shadow:0 6px 20px rgba(5,150,105,.3); }
.metric-card.red    { background:linear-gradient(135deg,#dc2626,#ef4444); box-shadow:0 6px 20px rgba(220,38,38,.35);
                      animation: fadeInUp .5s ease both, pulse-ring 2.5s infinite; }
.metric-label { font-size:.72rem; letter-spacing:1.5px; text-transform:uppercase; opacity:.85; margin-bottom:.4rem; font-weight:600; }
.metric-value { font-size:2rem; font-weight:900; line-height:1; animation: countUp .6s ease both; }
.metric-sub   { font-size:.78rem; opacity:.8; margin-top:.3rem; }
.metric-icon  { position:absolute; top:1rem; right:1.2rem; font-size:2rem; opacity:.25; }

.section-header {
    font-size:1.1rem; font-weight:700; color:var(--navy); padding:.4rem 0;
    border-bottom:2px solid var(--border); margin:1.5rem 0 .8rem;
    display:flex; align-items:center; gap:.5rem; animation: fadeInUp .4s ease both;
}

.field-card {
    background:white; border-radius:14px; padding:1rem 1.3rem; border-left:5px solid; margin-bottom:.65rem;
    box-shadow:0 2px 10px rgba(0,0,0,.06); display:grid; grid-template-columns:2fr 1.4fr 1fr 1fr 1.3fr;
    align-items:center; gap:1rem; animation: slide-in .4s ease both; transition: transform .15s, box-shadow .15s;
}
.field-card:hover { transform:translateX(4px); box-shadow:0 4px 18px rgba(0,0,0,.1); }
.field-card.ok       { border-color:#10b981; }
.field-card.watch    { border-color:#f59e0b; }
.field-card.high     { border-color:#f97316; }
.field-card.critical { border-color:#ef4444; animation: slide-in .4s ease both, pulse-ring 3s infinite; }
.field-name  { font-weight:700; color:var(--navy); font-size:.92rem; }
.field-sub   { font-size:.78rem; color:var(--muted); margin-top:.15rem; }
.field-risk  { font-size:1.5rem; font-weight:900; line-height:1; }
.field-risk.ok       { color:#059669; }
.field-risk.watch    { color:#d97706; }
.field-risk.high     { color:#ea580c; }
.field-risk.critical { color:#dc2626; animation: blink-danger 1.2s infinite; }
.field-label { font-size:.68rem; color:var(--muted); text-transform:uppercase; letter-spacing:.8px; }
.badge { display:inline-block; padding:.22rem .9rem; border-radius:20px; font-size:.72rem; font-weight:700; letter-spacing:.5px; }
.badge-ok       { background:#d1fae5; color:#065f46; }
.badge-watch    { background:#fef3c7; color:#92400e; }
.badge-high     { background:#ffedd5; color:#9a3412; }
.badge-critical { background:#fee2e2; color:#991b1b; }
.badge-disease  { background:#ede9fe; color:#5b21b6; }

.alert-box {
    border-radius:12px; padding:1rem 1.2rem; border-left:4px solid; margin-bottom:.65rem;
    box-shadow:0 2px 8px rgba(0,0,0,.06); display:flex; align-items:flex-start; gap:.8rem;
    animation: fadeInUp .4s ease both; transition:transform .15s;
}
.alert-box:hover { transform:translateX(4px); }
.alert-box.info   { border-color:var(--mid);    background:#f0fdf4; }
.alert-box.warn   { border-color:var(--warn);   background:#fffbeb; }
.alert-box.danger { border-color:var(--danger); background:#fef2f2; }
.alert-box.ok     { border-color:#10b981;       background:#ecfdf5; }
.alert-icon { font-size:1.4rem; flex-shrink:0; }
.alert-text { font-size:.88rem; color:var(--text); line-height:1.5; }
.alert-text b { color:var(--navy); }

.risk-bar { height:10px; border-radius:6px; margin:.3rem 0; transition: width .6s ease; }
.user-badge { text-align:center; padding:.7rem; background:rgba(255,255,255,.12); border-radius:10px; margin-bottom:1rem; }

.stButton>button {
    background: linear-gradient(135deg, var(--navy), var(--mid)) !important;
    color:white !important; border:none !important; border-radius:10px !important;
    padding:.55rem 1.8rem !important; font-weight:700 !important;
    font-family:'Outfit',sans-serif !important; font-size:.95rem !important;
    transition:all .2s !important; letter-spacing:.3px !important;
}
.stButton>button:hover { opacity:.88 !important; transform:translateY(-1px) !important; box-shadow:0 8px 20px rgba(46,139,87,.35) !important; }

.mono { font-family:'JetBrains Mono',monospace; font-size:.82rem; }
.form-panel { background:white; border-radius:16px; padding:1.5rem; box-shadow:0 4px 16px rgba(0,0,0,.07); border:1px solid var(--border); }
</style>
""", unsafe_allow_html=True)

# ── CONSTANTS ─────────────────────────────────────────────────────────────────
NAVY, BLUE, MID, ACCENT = '#12351f', '#1f5a34', '#2e8b57', '#84cc16'
AMBER, ORANGE, RED, GREEN, PURPLE = '#f59e0b', '#f97316', '#ef4444', '#059669', '#7c3aed'
CHART_COLORS = [ACCENT, MID, BLUE, AMBER, PURPLE, RED, '#10b981', '#3b82f6', ORANGE]

STATUS_ORDER = ["Healthy", "Watch", "High Risk", "Critical"]
STATUS_COLOR = {"Healthy": GREEN, "Watch": AMBER, "High Risk": ORANGE, "Critical": RED}

ACTIONS = {
    "Late Blight":        "Apply protectant fungicide, improve canopy airflow, scout lower leaves within 24h.",
    "Leaf Rust":          "Spot-treat with triazole fungicide; remove heavily infected leaves; avoid overhead irrigation.",
    "Powdery Mildew":     "Apply sulfur or potassium bicarbonate spray; reduce nitrogen; increase spacing.",
    "Root Rot":           "Stop irrigation, improve drainage, apply biocontrol (Trichoderma) to root zone.",
    "Nutrient Deficiency":"Collect soil sample; apply split nitrogen dose or foliar feed; re-scan in 7 days.",
    "Drought Stress":     "Increase irrigation frequency; check drip emitters and mulch the rows.",
    "Salinity Stress":    "Leach with low-EC water; review fertiliser salt load; gypsum if sodic.",
    "Unclassified Stress":"Ground-truth the zone with a field visit and leaf tissue sample.",
    "Healthy":            "No action. Continue routine monitoring.",
}

# ── AUTH ──────────────────────────────────────────────────────────────────────
# NOTE: demo credentials only. Replace with a real auth backend before deployment.
USERS = {
    "admin":    hashlib.sha256("admin123".encode("utf-8")).hexdigest(),
    "agronomist": hashlib.sha256("agri2026".encode("utf-8")).hexdigest(),
    "viewer":   hashlib.sha256("viewer".encode("utf-8")).hexdigest(),
}


def lay(title="", h=320, ml=10, mr=10, mt=44, mb=10, legend=False):
    return dict(
        title=dict(text=title, font=dict(color=NAVY, size=12, family='Outfit,sans-serif'), x=0),
        paper_bgcolor='white', plot_bgcolor='#f8faf7',
        font=dict(color='#475569', size=11, family='Outfit,sans-serif'),
        margin=dict(l=ml, r=mr, t=mt, b=mb), height=h, showlegend=legend,
    )


# ── SENSOR FUSION ENGINE ──────────────────────────────────────────────────────
def clip01(x):
    return float(max(0.0, min(1.0, x)))


def fuse(r, w):
    """Fuse multispectral indices + soil sensors + microclimate into one risk score.

    Returns a Series: Risk (0-100), Disease, Confidence, and 4 component scores (0-100).
    """
    # 1) Multispectral (drone/satellite): low NDVI and low red-edge (NDRE) = canopy stress
    veg      = clip01((0.75 - r["NDVI"]) / 0.50)
    rededge  = clip01((0.40 - r["NDRE"]) / 0.25)
    spectral = 0.5 * veg + 0.5 * rededge

    # 2) Soil moisture: optimum ~28 %, risk grows with distance from it
    moisture = clip01(abs(r["Soil Moisture"] - 28) / 20)

    # 3) Microclimate: humidity and leaf wetness drive fungal pressure
    climate = clip01(0.6 * (r["Humidity"] - 60) / 35 + 0.4 * (r["Leaf Wetness"] - 4) / 16)

    # 4) Soil chemistry: pH away from 6.5 and high salinity (EC)
    chem = clip01(0.5 * abs(r["Soil pH"] - 6.5) / 2.0 + 0.5 * max(0.0, r["EC"] - 1.5) / 2.5)

    total_w = max(1e-9, w["spectral"] + w["moisture"] + w["climate"] + w["chem"])
    risk = 100 * (w["spectral"] * spectral + w["moisture"] * moisture +
                  w["climate"] * climate + w["chem"] * chem) / total_w

    # Rule-based disease signature (swap for an ML model later)
    ndvi, ndre = r["NDVI"], r["NDRE"]
    sm, hum, lw = r["Soil Moisture"], r["Humidity"], r["Leaf Wetness"]
    if sm > 38 and ndre < 0.28:
        disease = "Root Rot"
    elif hum > 82 and lw > 10 and ndvi < 0.60:
        disease = "Late Blight"
    elif lw > 8 and hum > 70 and ndvi < 0.65:
        disease = "Leaf Rust"
    elif 55 <= hum <= 80 and ndre < 0.30 and sm < 26:
        disease = "Powdery Mildew"
    elif r["Nitrogen"] < 20 and ndre < 0.32:
        disease = "Nutrient Deficiency"
    elif sm < 15 and ndvi < 0.55:
        disease = "Drought Stress"
    elif r["EC"] > 3.0:
        disease = "Salinity Stress"
    elif risk < 30:
        disease = "Healthy"
    else:
        disease = "Unclassified Stress"

    conf = (100 - risk * 0.5) if disease == "Healthy" else (55 + risk * 0.4)
    return pd.Series({
        "Risk": round(risk, 1), "Disease": disease, "Confidence": round(min(99, conf), 0),
        "C_Spectral": round(spectral * 100, 1), "C_Moisture": round(moisture * 100, 1),
        "C_Climate": round(climate * 100, 1), "C_Chemistry": round(chem * 100, 1),
    })


# ── SEED DATA ─────────────────────────────────────────────────────────────────
def make_base_data():
    random.seed(7)
    now = datetime.now()
    # field, crop, zone, area_ha, NDVI, NDRE, GNDVI, moisture, pH, EC, soilT, humidity, leafwet, N_ppm
    recs = [
        ("North-01",  "Wheat",    "North Block", 12.5, 0.78, 0.42, 0.66, 27, 6.6, 1.1, 21, 58, 3,  38),
        ("North-02",  "Wheat",    "North Block",  9.8, 0.71, 0.37, 0.61, 25, 6.4, 1.3, 22, 64, 5,  33),
        ("North-03",  "Wheat",    "North Block", 14.2, 0.58, 0.27, 0.49, 24, 6.2, 1.2, 22, 72, 9,  27),
        ("East-01",   "Tomato",   "East Block",   6.4, 0.52, 0.24, 0.44, 31, 6.0, 1.6, 24, 88, 13, 29),
        ("East-02",   "Tomato",   "East Block",   5.9, 0.74, 0.40, 0.63, 29, 6.5, 1.4, 23, 66, 4,  36),
        ("East-03",   "Tomato",   "East Block",   7.1, 0.49, 0.22, 0.41, 33, 5.9, 1.8, 25, 91, 15, 25),
        ("South-01",  "Rice",     "South Block", 18.3, 0.80, 0.44, 0.68, 40, 6.8, 1.0, 26, 70, 6,  40),
        ("South-02",  "Rice",     "South Block", 16.0, 0.46, 0.20, 0.40, 44, 6.7, 1.1, 26, 78, 7,  30),
        ("South-03",  "Rice",     "South Block", 11.7, 0.69, 0.35, 0.58, 38, 6.9, 1.2, 25, 74, 6,  34),
        ("West-01",   "Cotton",   "West Block",  20.4, 0.62, 0.30, 0.52, 22, 7.0, 1.5, 28, 62, 4,  15),
        ("West-02",   "Cotton",   "West Block",  15.5, 0.48, 0.25, 0.42, 12, 7.4, 2.1, 30, 45, 2,  22),
        ("West-03",   "Cotton",   "West Block",  13.1, 0.55, 0.26, 0.47, 18, 7.8, 3.6, 29, 52, 3,  26),
        ("Orchard-A", "Grapes",   "Orchard",      8.2, 0.67, 0.31, 0.56, 21, 6.5, 1.2, 22, 68, 6,  30),
        ("Orchard-B", "Grapes",   "Orchard",      7.4, 0.60, 0.28, 0.50, 20, 6.6, 1.3, 22, 66, 5,  28),
        ("Maize-01",  "Maize",    "North Block", 17.0, 0.76, 0.41, 0.65, 26, 6.3, 1.2, 24, 60, 4,  37),
        ("Maize-02",  "Maize",    "East Block",  10.6, 0.57, 0.31, 0.48, 23, 6.1, 1.4, 25, 63, 4,  17),
    ]
    rows = []
    for f, crop, zone, area, ndvi, ndre, gndvi, sm, ph, ec, st_, hum, lw, n in recs:
        rows.append({
            "Field": f, "Crop": crop, "Zone": zone, "Area (ha)": area,
            "NDVI": ndvi, "NDRE": ndre, "GNDVI": gndvi,
            "Soil Moisture": sm, "Soil pH": ph, "EC": ec, "Soil Temp": st_,
            "Humidity": hum, "Leaf Wetness": lw, "Nitrogen": n,
            "Sensors Online": random.choice([True, True, True, True, False]),
            "Last Scan": now - timedelta(hours=random.randint(1, 36)),
        })
    return pd.DataFrame(rows)


def apply_fusion(df, w, watch, high, crit):
    if df.empty:
        for c in ["Risk", "Disease", "Confidence", "C_Spectral", "C_Moisture", "C_Climate", "C_Chemistry", "Status"]:
            df[c] = []
        return df
    fused = df.apply(lambda r: fuse(r, w), axis=1)
    df = pd.concat([df.reset_index(drop=True), fused.reset_index(drop=True)], axis=1)

    def status(x):
        if x >= crit:  return "Critical"
        if x >= high:  return "High Risk"
        if x >= watch: return "Watch"
        return "Healthy"
    df["Status"] = df["Risk"].apply(status)
    return df


def make_history(row, days=30):
    """Simulated 30-day sensor/spectral history ending at the field's current values."""
    rng = np.random.default_rng(zlib.crc32(row["Field"].encode()))
    t = np.linspace(0, 1, days)
    drop = 0.22 * (row["Risk"] / 100)
    ndvi = row["NDVI"] + drop * (1 - t) + rng.normal(0, 0.012, days)
    ndre = row["NDRE"] + drop * 0.6 * (1 - t) + rng.normal(0, 0.008, days)
    moist = row["Soil Moisture"] + rng.normal(0, 2.0, days).cumsum() * 0.25
    hum = row["Humidity"] + rng.normal(0, 3.0, days)
    dates = [datetime.now() - timedelta(days=days - 1 - i) for i in range(days)]
    return pd.DataFrame({"Date": dates, "NDVI": ndvi, "NDRE": ndre, "Moisture": moist, "Humidity": hum})


def make_zone_grid(row, n=12):
    """Simulated within-field risk map (hotspot centred randomly)."""
    rng = np.random.default_rng(zlib.crc32(row["Field"].encode()) + 1)
    cx, cy = rng.uniform(2, n - 3, 2)
    yy, xx = np.mgrid[0:n, 0:n]
    hotspot = np.exp(-(((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * 3.0 ** 2)))
    grid = row["Risk"] * (0.55 + 0.7 * hotspot) + rng.normal(0, 3, (n, n))
    return np.clip(grid, 0, 100)


# ── HTML HELPERS ──────────────────────────────────────────────────────────────
def card_html(cls, icon, label, value, sub=""):
    sub_html = f'<div class="metric-sub">{sub}</div>' if sub else ''
    return (f'<div class="metric-card {cls}"><div class="metric-icon">{icon}</div>'
            f'<div class="metric-label">{label}</div><div class="metric-value">{value}</div>{sub_html}</div>')


def alert_html(kind, icon, title, detail=""):
    det = f'<br><span style="color:#64748b;font-size:.82rem;">{detail}</span>' if detail else ''
    return (f'<div class="alert-box {kind}"><div class="alert-icon">{icon}</div>'
            f'<div class="alert-text"><b>{title}</b>{det}</div></div>')


def status_cls(s):
    return {"Healthy": "ok", "Watch": "watch", "High Risk": "high", "Critical": "critical"}.get(s, "ok")


def badge(s):
    return f'<span class="badge badge-{status_cls(s)}">{s}</span>'


def risk_bar(risk):
    color = ACCENT if risk < 30 else AMBER if risk < 50 else ORANGE if risk < 70 else RED
    return f'<div class="risk-bar" style="width:{max(4, min(100, risk)):.0f}%;background:{color};"></div>'


# ── LOGIN PAGE ────────────────────────────────────────────────────────────────
def login_page():
    _, c2, _ = st.columns([1, 1.1, 1])
    with c2:
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.markdown("""
        <div class="login-card">
          <div class="login-logo">
            <span class="icon">🌾</span>
            <h1>AgriFusion Engine</h1>
            <p>Multispectral Crop Health &amp; Soil Sensor Data Fusion for Disease Detection</p>
          </div>
        </div>""", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        with st.form("login_form"):
            username = st.text_input("👤 Username", placeholder="Enter username")
            password = st.text_input("🔒 Password", type="password", placeholder="Enter password")
            submit = st.form_submit_button("Sign In →", use_container_width=True)
        if submit:
            u = username.strip()
            ph = hashlib.sha256(password.strip().encode("utf-8")).hexdigest()
            if u in USERS and USERS[u] == ph:
                st.session_state.logged_in = True
                st.session_state.username = u
                st.rerun()
            else:
                st.error("❌ Invalid credentials.")
        st.caption("Default: **admin** / **admin123**")


# ── MAIN APP ──────────────────────────────────────────────────────────────────
def main_app():
    base = make_base_data()
    if st.session_state.get("custom_rows"):
        base = pd.concat([base, pd.DataFrame(st.session_state.custom_rows)], ignore_index=True)

    # Sidebar
    with st.sidebar:
        st.markdown("""
        <div style='text-align:center;padding:1.2rem 0;'>
          <div style='font-size:2.8rem;'>🌾</div>
          <h2 style='margin:0;font-size:1.4rem;font-family:Outfit,sans-serif;font-weight:900;'>AgriFusion</h2>
          <p style='font-size:.72rem;opacity:.65;margin:0;letter-spacing:1px;'>SMART AGRICULTURE ANALYTICS</p>
        </div>""", unsafe_allow_html=True)
        st.markdown("---")
        st.markdown(f"""
        <div class="user-badge"><b style='font-size:.95rem;'>{st.session_state.username}</b><br>
        <small style='opacity:.7;font-size:.72rem;letter-spacing:1px;'>FARM ANALYST</small></div>""",
                    unsafe_allow_html=True)
        st.markdown("---")

        st.markdown("<div style='font-size:.7rem;letter-spacing:1.5px;margin-bottom:.6rem;'>FILTER VIEW</div>",
                    unsafe_allow_html=True)
        zone_filter = st.selectbox("Zone", ["All"] + sorted(base["Zone"].unique().tolist()),
                                   label_visibility="collapsed")
        crop_filter = st.multiselect("Crop", sorted(base["Crop"].unique().tolist()),
                                     default=sorted(base["Crop"].unique().tolist()),
                                     label_visibility="collapsed")
        status_filter = st.multiselect("Status", STATUS_ORDER, default=STATUS_ORDER,
                                       label_visibility="collapsed")

        st.markdown("---")
        st.markdown("<div style='font-size:.7rem;letter-spacing:1.5px;margin-bottom:.6rem;'>RISK THRESHOLDS</div>",
                    unsafe_allow_html=True)
        watch_t = st.slider("Watch ≥", 10, 50, 30)
        high_t = st.slider("High Risk ≥", 30, 75, 50)
        crit_t = st.slider("Critical ≥", 50, 95, 70)

        st.markdown("---")
        st.markdown("<div style='font-size:.7rem;letter-spacing:1.5px;margin-bottom:.6rem;'>FUSION WEIGHTS</div>",
                    unsafe_allow_html=True)
        w = {
            "spectral": st.slider("Multispectral", 0.0, 1.0, 0.40, 0.05),
            "moisture": st.slider("Soil moisture", 0.0, 1.0, 0.20, 0.05),
            "climate":  st.slider("Microclimate", 0.0, 1.0, 0.25, 0.05),
            "chem":     st.slider("Soil chemistry", 0.0, 1.0, 0.15, 0.05),
        }
        st.markdown("---")
        st.caption("AgriFusion Engine v1.0\nStreamlit · Python")
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.rerun()

    # Fusion + filters
    full = apply_fusion(base.copy(), w, watch_t, high_t, crit_t)
    dff = full.copy()
    if zone_filter != "All":
        dff = dff[dff["Zone"] == zone_filter]
    if crop_filter:
        dff = dff[dff["Crop"].isin(crop_filter)]
    if status_filter:
        dff = dff[dff["Status"].isin(status_filter)]

    # Header
    st.markdown("<div class='page-title'>🌾 Multispectral Crop Health &amp; Soil Sensor Data Fusion Engine</div>",
                unsafe_allow_html=True)
    st.markdown("<div class='page-subtitle'>Smart Agriculture Analytics · drone/satellite indices + in-field sensors → disease detection</div>",
                unsafe_allow_html=True)

    # Metrics
    total = len(dff)
    n_ok = int((dff["Status"] == "Healthy").sum())
    n_watch = int((dff["Status"] == "Watch").sum())
    n_high = int((dff["Status"] == "High Risk").sum())
    n_crit = int((dff["Status"] == "Critical").sum())
    avg_ndvi = dff["NDVI"].mean() if total else 0
    avg_sm = dff["Soil Moisture"].mean() if total else 0
    area_risk = dff[dff["Status"].isin(["High Risk", "Critical"])]["Area (ha)"].sum() if total else 0
    online = int(dff["Sensors Online"].sum()) if total else 0
    n_dis = dff[dff["Disease"] != "Healthy"]["Disease"].nunique() if total else 0

    m1, m2, m3, m4 = st.columns(4)
    with m1: st.markdown(card_html("teal", "🌱", "FIELDS MONITORED", str(total), f"{dff['Area (ha)'].sum():.1f} ha total"), unsafe_allow_html=True)
    with m2: st.markdown(card_html("green", "✅", "HEALTHY", str(n_ok), "within normal range"), unsafe_allow_html=True)
    with m3: st.markdown(card_html("amber", "⚠️", "WATCH / HIGH RISK", str(n_watch + n_high), "early stress detected"), unsafe_allow_html=True)
    with m4: st.markdown(card_html("red", "🚨", "CRITICAL", str(n_crit), "immediate scouting needed"), unsafe_allow_html=True)

    m5, m6, m7, m8 = st.columns(4)
    with m5: st.markdown(card_html("green", "🛰", "AVG NDVI", f"{avg_ndvi:.2f}", "canopy greenness"), unsafe_allow_html=True)
    with m6: st.markdown(card_html("blue", "💧", "AVG SOIL MOISTURE", f"{avg_sm:.1f}%", "volumetric"), unsafe_allow_html=True)
    with m7: st.markdown(card_html("purple", "🦠", "DISEASE TYPES", str(n_dis), f"{area_risk:.1f} ha at high risk"), unsafe_allow_html=True)
    with m8: st.markdown(card_html("teal", "📡", "SENSORS ONLINE", f"{online}/{total}", "field gateways"), unsafe_allow_html=True)

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🌱 Field Inventory", "🚨 Alerts & Actions", "📈 Analytics", "🔬 Field Deep-Dive", "➕ Add Data",
    ])

    # ═══ TAB 1 — FIELD INVENTORY ═════════════════════════════════════════════
    with tab1:
        st.markdown("<div class='section-header'>🌱 Field Inventory</div>", unsafe_allow_html=True)
        search = st.text_input("🔍 Search field or crop…", placeholder="e.g. Tomato or East-03",
                               label_visibility="collapsed")
        view = dff
        if search:
            mask = view["Field"].str.contains(search, case=False) | view["Crop"].str.contains(search, case=False)
            view = view[mask]
        st.caption(f"Showing {len(view)} fields")

        st.markdown("""
        <div style='display:grid;grid-template-columns:2fr 1.4fr 1fr 1fr 1.3fr;gap:1rem;padding:.4rem 1.3rem;
            font-size:.7rem;font-weight:700;color:#94a3b8;text-transform:uppercase;letter-spacing:1px;'>
          <div>Field / Crop</div><div>Spectral &amp; Soil</div><div>Risk Score</div><div>Status</div><div>Diagnosis</div>
        </div>""", unsafe_allow_html=True)

        for _, r in view.sort_values("Risk", ascending=False).iterrows():
            cls = status_cls(r["Status"])
            sensor = "📡" if r["Sensors Online"] else "⚠️ offline"
            st.markdown(f"""
            <div class="field-card {cls}">
              <div>
                <div class="field-name">{r['Field']} {sensor}</div>
                <div class="field-sub">{r['Crop']} · {r['Zone']} · {r['Area (ha)']} ha</div>
                {risk_bar(r['Risk'])}
              </div>
              <div>
                <div class="mono">NDVI {r['NDVI']:.2f} · NDRE {r['NDRE']:.2f}</div>
                <div class="field-sub">Moist {r['Soil Moisture']:.0f}% · pH {r['Soil pH']:.1f} · EC {r['EC']:.1f}</div>
              </div>
              <div><div class="field-risk {cls}">{r['Risk']:.0f}</div><div class="field-label">/ 100</div></div>
              <div>{badge(r['Status'])}</div>
              <div><span class="badge badge-disease">{r['Disease']}</span>
                   <div class="field-sub">{r['Confidence']:.0f}% confidence</div></div>
            </div>""", unsafe_allow_html=True)

    # ═══ TAB 2 — ALERTS & ACTIONS ════════════════════════════════════════════
    with tab2:
        groups = [
            ("Critical", "danger", "🚨", "Critical — Send Scouts Now"),
            ("High Risk", "warn", "🔥", "High Risk — Act Within 48 Hours"),
            ("Watch", "info", "👀", "Watch — Monitor Closely"),
        ]
        shown = False
        for status, kind, icon, header in groups:
            sub = dff[dff["Status"] == status].sort_values("Risk", ascending=False)
            if sub.empty:
                continue
            shown = True
            st.markdown(f"<div class='section-header'>{icon} {header}</div>", unsafe_allow_html=True)
            for _, r in sub.iterrows():
                st.markdown(alert_html(
                    kind, icon,
                    f"{r['Field']} ({r['Crop']}) — {r['Disease']} · risk {r['Risk']:.0f}/100",
                    f"NDVI {r['NDVI']:.2f} · NDRE {r['NDRE']:.2f} · moisture {r['Soil Moisture']:.0f}% · "
                    f"humidity {r['Humidity']:.0f}%<br><b>Recommended:</b> {ACTIONS.get(r['Disease'], '')}"),
                    unsafe_allow_html=True)

        offline = dff[~dff["Sensors Online"]]
        if not offline.empty:
            st.markdown("<div class='section-header'>📡 Sensor Gateways Offline</div>", unsafe_allow_html=True)
            st.markdown(alert_html("info", "📡", f"{len(offline)} fields have offline sensors",
                                   ", ".join(offline["Field"].tolist())), unsafe_allow_html=True)
        if not shown:
            st.markdown(alert_html("ok", "✅", "All fields healthy", "No action required."), unsafe_allow_html=True)

        st.markdown("<div class='section-header'>⚡ Quick Actions</div>", unsafe_allow_html=True)
        a1, a2, a3, a4 = st.columns(4)
        with a1:
            if st.button("🛰 Request Drone Flight", use_container_width=True):
                st.success("✅ Drone survey queued for Critical / High Risk fields.")
        with a2:
            if st.button("📧 Send Alert to Agronomist", use_container_width=True):
                st.success("✅ Alert summary queued.")
        with a3:
            if st.button("🔄 Re-run Fusion", use_container_width=True):
                st.success("✅ Fusion model re-run on latest sensor data.")
        with a4:
            rep = dff[dff["Status"] != "Healthy"][["Field", "Crop", "Zone", "Status", "Risk", "Disease", "Confidence"]]
            st.download_button("⬇ Download Alert CSV", data=rep.to_csv(index=False),
                               file_name="crop_alerts.csv", mime="text/csv", use_container_width=True)

    # ═══ TAB 3 — ANALYTICS ═══════════════════════════════════════════════════
    with tab3:
        if dff.empty:
            st.info("No fields match the current filters.")
        else:
            v1, v2 = st.columns(2, gap="medium")
            with v1:
                sc = dff["Status"].value_counts()
                fig = go.Figure(go.Pie(
                    labels=sc.index.tolist(), values=sc.values, hole=0.55,
                    marker=dict(colors=[STATUS_COLOR[s] for s in sc.index], line=dict(color='white', width=2)),
                    hovertemplate='<b>%{label}</b>: %{value} fields (%{percent})<extra></extra>'))
                fig.update_layout(**lay("FIELD HEALTH STATUS", h=340, legend=True),
                                  annotations=[dict(text=f"<b>{total}</b><br>fields", x=.5, y=.5,
                                                    showarrow=False, font=dict(size=16, color=NAVY))])
                st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})

            with v2:
                dc = dff["Disease"].value_counts()
                fig = go.Figure(go.Bar(x=dc.values, y=dc.index, orientation='h', text=dc.values,
                                       textposition='outside',
                                       marker=dict(color=list(range(len(dc))),
                                                   colorscale=[[0, '#bbf7d0'], [.5, MID], [1, NAVY]]),
                                       hovertemplate='<b>%{y}</b>: %{x} fields<extra></extra>'))
                fig.update_layout(**lay("DETECTED CONDITIONS", h=340),
                                  xaxis=dict(gridcolor='#e2e8f0'), yaxis=dict(autorange='reversed'))
                st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})

            v3, v4 = st.columns(2, gap="medium")
            with v3:
                fig = go.Figure(go.Scatter(
                    x=dff["NDVI"], y=dff["NDRE"], mode='markers+text', text=dff["Field"],
                    textposition='top center', textfont=dict(size=9),
                    marker=dict(size=dff["Area (ha)"] * 1.4 + 8, color=dff["Risk"],
                                colorscale=[[0, ACCENT], [.5, AMBER], [1, RED]], cmin=0, cmax=100,
                                showscale=True, colorbar=dict(title="Risk"),
                                line=dict(color='white', width=1)),
                    hovertemplate='<b>%{text}</b><br>NDVI %{x:.2f} · NDRE %{y:.2f}<extra></extra>'))
                fig.update_layout(**lay("NDVI vs NDRE (size = area, colour = risk)", h=360),
                                  xaxis=dict(title="NDVI", gridcolor='#e2e8f0'),
                                  yaxis=dict(title="NDRE", gridcolor='#e2e8f0'))
                st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})

            with v4:
                fig = go.Figure(go.Scatter(
                    x=dff["Soil Moisture"], y=dff["Humidity"], mode='markers',
                    text=dff["Field"] + " · " + dff["Disease"],
                    marker=dict(size=14, color=[STATUS_COLOR[s] for s in dff["Status"]],
                                line=dict(color='white', width=1.5)),
                    hovertemplate='<b>%{text}</b><br>Moisture %{x}% · Humidity %{y}%<extra></extra>'))
                fig.update_layout(**lay("SOIL MOISTURE vs AIR HUMIDITY", h=360),
                                  xaxis=dict(title="Soil moisture (%)", gridcolor='#e2e8f0'),
                                  yaxis=dict(title="Humidity (%)", gridcolor='#e2e8f0'))
                st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})

            v5, v6 = st.columns(2, gap="medium")
            with v5:
                top = dff.sort_values("Risk", ascending=False).head(10)
                fig = go.Figure()
                for col, name, color in [("C_Spectral", "Multispectral", MID), ("C_Moisture", "Soil moisture", '#3b82f6'),
                                         ("C_Climate", "Microclimate", AMBER), ("C_Chemistry", "Soil chemistry", PURPLE)]:
                    fig.add_trace(go.Bar(name=name, x=top["Field"], y=top[col], marker_color=color))
                fig.update_layout(**lay("RISK DRIVERS — TOP 10 FIELDS", h=330, legend=True), barmode='group',
                                  xaxis=dict(tickangle=-30), yaxis=dict(gridcolor='#e2e8f0', title="Component score"),
                                  legend=dict(orientation='h', y=-0.3, font=dict(size=10)))
                st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})

            with v6:
                cr = dff.groupby("Crop")["Risk"].mean().sort_values(ascending=False)
                fig = go.Figure(go.Bar(x=cr.index, y=cr.values.round(1), text=cr.values.round(0),
                                       textposition='outside',
                                       marker=dict(color=cr.values, colorscale=[[0, ACCENT], [.5, AMBER], [1, RED]]),
                                       hovertemplate='<b>%{x}</b>: avg risk %{y}<extra></extra>'))
                fig.update_layout(**lay("AVERAGE RISK BY CROP", h=330),
                                  yaxis=dict(gridcolor='#e2e8f0', title="Risk score", range=[0, 100]))
                st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})

    # ═══ TAB 4 — FIELD DEEP-DIVE ═════════════════════════════════════════════
    with tab4:
        if dff.empty:
            st.info("No fields match the current filters.")
        else:
            sel = st.selectbox("Select field", dff.sort_values("Risk", ascending=False)["Field"].tolist())
            r = dff[dff["Field"] == sel].iloc[0]

            d1, d2, d3, d4 = st.columns(4)
            d1.metric("Risk score", f"{r['Risk']:.0f}/100", r["Status"], delta_color="off")
            d2.metric("Diagnosis", r["Disease"], f"{r['Confidence']:.0f}% confidence", delta_color="off")
            d3.metric("NDVI / NDRE", f"{r['NDVI']:.2f} / {r['NDRE']:.2f}")
            d4.metric("Soil moisture / pH", f"{r['Soil Moisture']:.0f}% / {r['Soil pH']:.1f}")
            st.markdown(alert_html("info", "💡", "Recommended action", ACTIONS.get(r["Disease"], "")),
                        unsafe_allow_html=True)

            hist = make_history(r)
            c1, c2 = st.columns(2, gap="medium")
            with c1:
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=hist["Date"], y=hist["NDVI"], name="NDVI", mode="lines",
                                         line=dict(color=MID, width=3)))
                fig.add_trace(go.Scatter(x=hist["Date"], y=hist["NDRE"], name="NDRE", mode="lines",
                                         line=dict(color=AMBER, width=3)))
                fig.update_layout(**lay("30-DAY VEGETATION INDEX TREND", h=320, legend=True),
                                  xaxis=dict(gridcolor='#e2e8f0'), yaxis=dict(gridcolor='#e2e8f0'),
                                  legend=dict(orientation='h', y=-0.2))
                st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
            with c2:
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=hist["Date"], y=hist["Moisture"], name="Soil moisture %",
                                         line=dict(color='#3b82f6', width=3)))
                fig.add_trace(go.Scatter(x=hist["Date"], y=hist["Humidity"], name="Humidity %",
                                         line=dict(color=PURPLE, width=2, dash='dot')))
                fig.update_layout(**lay("30-DAY SOIL & CLIMATE SENSORS", h=320, legend=True),
                                  xaxis=dict(gridcolor='#e2e8f0'), yaxis=dict(gridcolor='#e2e8f0'),
                                  legend=dict(orientation='h', y=-0.2))
                st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})

            c3, c4 = st.columns(2, gap="medium")
            with c3:
                # Approximate 5-band reflectance derived from the field's NDVI / NDRE
                nir = 0.45
                red = nir * (1 - r["NDVI"]) / (1 + r["NDVI"])
                redge = nir * (1 - r["NDRE"]) / (1 + r["NDRE"])
                hr = nir * (1 - 0.80) / (1 + 0.80)
                hre = nir * (1 - 0.45) / (1 + 0.45)
                bands = ["Blue 490", "Green 560", "Red 665", "RedEdge 740", "NIR 842"]
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=bands, y=[0.04, 0.09, hr, hre, nir], name="Healthy reference",
                                         line=dict(color=ACCENT, width=3, dash='dash')))
                fig.add_trace(go.Scatter(x=bands, y=[0.05, 0.10, red, redge, nir], name=sel,
                                         line=dict(color=RED if r["Risk"] >= high_t else MID, width=3),
                                         mode='lines+markers'))
                fig.update_layout(**lay("SPECTRAL SIGNATURE (approx.)", h=320, legend=True),
                                  yaxis=dict(title="Reflectance", gridcolor='#e2e8f0'),
                                  legend=dict(orientation='h', y=-0.2))
                st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
            with c4:
                grid = make_zone_grid(r)
                fig = go.Figure(go.Heatmap(z=grid, colorscale=[[0, '#bbf7d0'], [.4, AMBER], [.7, RED], [1, '#7f1d1d']],
                                           zmin=0, zmax=100, colorbar=dict(title="Risk"),
                                           hovertemplate='Zone (%{x},%{y}): risk %{z:.0f}<extra></extra>'))
                fig.update_layout(**lay("IN-FIELD RISK MAP (simulated zones)", h=320),
                                  xaxis=dict(showticklabels=False), yaxis=dict(showticklabels=False, autorange='reversed'))
                st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})

    # ═══ TAB 5 — ADD DATA ════════════════════════════════════════════════════
    with tab5:
        st.markdown("<div class='section-header'>➕ Register Field / Sensor Reading</div>", unsafe_allow_html=True)
        f1, f2, f3 = st.columns(3, gap="large")
        with f1:
            n_field = st.text_input("🌱 Field name", placeholder="e.g. North-04")
            n_crop = st.selectbox("🌾 Crop", ["Wheat", "Rice", "Tomato", "Cotton", "Grapes", "Maize", "Other"])
            n_zone = st.text_input("📍 Zone", value="North Block")
            n_area = st.number_input("📐 Area (ha)", 0.1, 500.0, 10.0)
        with f2:
            n_ndvi = st.slider("NDVI", 0.0, 1.0, 0.70, 0.01)
            n_ndre = st.slider("NDRE", 0.0, 0.8, 0.35, 0.01)
            n_gndvi = st.slider("GNDVI", 0.0, 1.0, 0.60, 0.01)
            n_n = st.number_input("Nitrogen (ppm)", 0, 100, 30)
        with f3:
            n_sm = st.slider("Soil moisture (%)", 0, 60, 27)
            n_ph = st.slider("Soil pH", 4.0, 9.0, 6.5, 0.1)
            n_ec = st.slider("EC (dS/m)", 0.0, 6.0, 1.2, 0.1)
            n_hum = st.slider("Air humidity (%)", 10, 100, 65)
            n_lw = st.slider("Leaf wetness (hrs/day)", 0, 24, 4)
            n_st = st.slider("Soil temp (°C)", 5, 45, 24)

        new_row = {
            "Field": n_field or "New-Field", "Crop": n_crop, "Zone": n_zone, "Area (ha)": n_area,
            "NDVI": n_ndvi, "NDRE": n_ndre, "GNDVI": n_gndvi, "Soil Moisture": n_sm, "Soil pH": n_ph,
            "EC": n_ec, "Soil Temp": n_st, "Humidity": n_hum, "Leaf Wetness": n_lw, "Nitrogen": n_n,
            "Sensors Online": True, "Last Scan": datetime.now(),
        }
        preview = fuse(pd.Series(new_row), w)
        st.markdown(alert_html(
            "danger" if preview["Risk"] >= crit_t else "warn" if preview["Risk"] >= watch_t else "ok",
            "🔬", f"Live prediction: {preview['Disease']} · risk {preview['Risk']:.0f}/100",
            f"Confidence {preview['Confidence']:.0f}% · {ACTIONS.get(preview['Disease'], '')}"),
            unsafe_allow_html=True)

        if st.button("➕ Register Field"):
            if n_field:
                st.session_state.setdefault("custom_rows", []).append(new_row)
                st.success(f"✅ **{n_field}** added to the monitoring list.")
                st.rerun()
            else:
                st.error("❌ Please enter a field name.")

        st.markdown("<div class='section-header'>📤 Bulk Import (sensor CSV)</div>", unsafe_allow_html=True)
        st.info("CSV columns: `Field, Crop, Zone, Area (ha), NDVI, NDRE, GNDVI, Soil Moisture, Soil pH, EC, "
                "Soil Temp, Humidity, Leaf Wetness, Nitrogen`")
        up = st.file_uploader("Upload CSV", type=["csv"], label_visibility="hidden")
        if up:
            try:
                imp = pd.read_csv(up)
                need = ["Field", "Crop", "Zone", "Area (ha)", "NDVI", "NDRE", "GNDVI", "Soil Moisture",
                        "Soil pH", "EC", "Soil Temp", "Humidity", "Leaf Wetness", "Nitrogen"]
                missing = [c for c in need if c not in imp.columns]
                if missing:
                    st.error(f"❌ Missing columns: {', '.join(missing)}")
                else:
                    st.dataframe(imp.head(10), use_container_width=True)
                    if st.button("Import these rows"):
                        imp["Sensors Online"] = True
                        imp["Last Scan"] = datetime.now()
                        st.session_state.setdefault("custom_rows", []).extend(imp[need + ["Sensors Online", "Last Scan"]].to_dict("records"))
                        st.success(f"✅ {len(imp)} fields imported.")
                        st.rerun()
            except Exception as e:
                st.error(f"❌ Error parsing CSV: {e}")


# ── ENTRY POINT ───────────────────────────────────────────────────────────────
def main():
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
        st.session_state.username = ""
    if not st.session_state.logged_in:
        login_page()
    else:
        main_app()


if __name__ == "__main__":
    main()