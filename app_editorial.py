import streamlit.components.v1 as components
import streamlit as st
import pandas as pd
from datetime import datetime
import random

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="THE SOULED STORE — Editorial Archive",
    page_icon="👻",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# 2. LUXURY EDITORIAL CSS SYSTEM
# ==========================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,600&family=Plus+Jakarta+Sans:wght@300;400;500;600&display=swap');

:root {
    --bg-alabaster: #F7F5F0;
    --bg-pure: #FFFFFF;
    --bg-sand: #ECE8DF;
    --ink-obsidian: #111111;
    --ink-charcoal: #2C2A27;
    --ink-taupe: #6E6A63;
    --accent-terracotta: #B8332A;
    --accent-gold: #C68B3C;
    --border-fine: #DFDBD2;
}

/* Base Canvas & Container Spacing */
.stApp {
    background-color: var(--bg-alabaster);
    color: var(--ink-obsidian);
    font-family: 'Plus Jakarta Sans', sans-serif;
}
.block-container {
    padding-top: 1.5rem !important;
    padding-bottom: 4rem !important;
    padding-left: 3.5rem !important;
    padding-right: 3.5rem !important;
    max-width: 1440px !important;
}

/* Strip Default Streamlit Chrome */
#MainMenu, footer, header, [data-testid="stToolbar"], [data-testid="stDecoration"] {
    display: none !important;
}

/* Editorial Typography */
.serif-display {
    font-family: 'Cormorant Garamond', Georgia, serif;
    letter-spacing: -0.025em;
    line-height: 0.98;
    font-weight: 500;
}
.kicker {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 0.68rem;
    font-weight: 600;
    letter-spacing: 0.22em;
    text-transform: uppercase;
    color: var(--ink-taupe);
}

/* Top Minimalist Navigation Bar */
.nav-strip {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 14px 0 18px 0;
    border-bottom: 1px solid var(--border-fine);
    margin-bottom: 28px;
}
.brand-wordmark {
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.75rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    color: var(--ink-obsidian);
    text-transform: uppercase;
}
.nav-pill {
    font-size: 0.7rem;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: var(--ink-charcoal);
    background: var(--bg-sand);
    padding: 6px 14px;
    border-radius: 999px;
}

/* Magazine Split Hero */
.hero-grid {
    display: grid;
    grid-template-columns: 1.35fr 1fr;
    background: var(--bg-pure);
    border: 1px solid var(--border-fine);
    margin-bottom: 42px;
}
.hero-left {
    padding: 56px 52px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}
.hero-headline {
    font-family: 'Cormorant Garamond', serif;
    font-size: 4.3rem;
    line-height: 0.96;
    font-weight: 500;
    color: var(--ink-obsidian);
    margin: 18px 0 22px 0;
}
.hero-headline i {
    font-style: italic;
    font-weight: 400;
    color: var(--ink-charcoal);
}
.hero-copy {
    font-size: 0.96rem;
    line-height: 1.7;
    color: var(--ink-taupe);
    max-width: 520px;
    margin-bottom: 32px;
}
.hero-metrics-bar {
    display: flex;
    gap: 36px;
    padding-top: 22px;
    border-top: 1px solid var(--border-fine);
}
.hero-right {
    background: var(--ink-obsidian);
    color: var(--bg-alabaster);
    padding: 44px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    position: relative;
    overflow: hidden;
}
.hero-arch-preview {
    width: 100%;
    height: 310px;
    border-radius: 180px 180px 0 0;
    overflow: hidden;
    margin: 18px 0;
    border: 1px solid rgba(255,255,255,0.14);
}
.hero-arch-preview img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    filter: contrast(1.06);
}

/* Editorial Lookbook Product Cards */
.lookbook-card {
    background: var(--bg-pure);
    border: 1px solid var(--border-fine);
    padding: 22px 22px 18px 22px;
    transition: all 0.35s cubic-bezier(0.16, 1, 0.3, 1);
    margin-bottom: 10px;
}
.lookbook-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 22px 44px rgba(17, 17, 17, 0.07);
    border-color: var(--ink-obsidian);
}
.arch-img-wrap {
    width: 100%;
    height: 320px;
    border-radius: 170px 170px 0 0;
    overflow: hidden;
    background: var(--bg-sand);
    margin-bottom: 20px;
}
.arch-img-wrap img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.6s ease;
}
.lookbook-card:hover .arch-img-wrap img {
    transform: scale(1.05);
}
.drop-pill {
    display: inline-block;
    font-size: 0.63rem;
    font-weight: 600;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    padding: 4px 10px;
    background: var(--bg-alabaster);
    border: 1px solid var(--border-fine);
    color: var(--ink-obsidian);
    margin-bottom: 10px;
}

/* Luxury Action Buttons */
.stButton > button {
    background-color: var(--ink-obsidian) !important;
    color: var(--bg-alabaster) !important;
    border: 1px solid var(--ink-obsidian) !important;
    border-radius: 0px !important;
    padding: 0.7rem 1.4rem !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 0.72rem !important;
    font-weight: 500 !important;
    letter-spacing: 0.18em !important;
    text-transform: uppercase !important;
    width: 100% !important;
    transition: all 0.25s ease !important;
}
.stButton > button:hover {
    background-color: transparent !important;
    color: var(--ink-obsidian) !important;
}

/* Editorial Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 36px;
    border-bottom: 1px solid var(--border-fine);
    background: transparent;
    margin-bottom: 24px;
}
.stTabs [data-baseweb="tab"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 0.74rem;
    font-weight: 500;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: var(--ink-taupe);
    padding: 12px 0;
    background: transparent !important;
}
.stTabs [aria-selected="true"] {
    color: var(--ink-obsidian) !important;
    border-bottom: 2px solid var(--ink-obsidian) !important;
    font-weight: 600 !important;
}

/* Dark Obsidian Diagnostic Card */
.obsidian-card {
    background: var(--ink-obsidian);
    color: var(--bg-alabaster);
    padding: 38px;
    border: 1px solid var(--ink-obsidian);
}
.editorial-callout {
    background: var(--bg-pure);
    border: 1px solid var(--border-fine);
    border-left: 4px solid var(--ink-obsidian);
    padding: 24px 28px;
    margin-bottom: 22px;
}

/* Clean Radio Pills */
div[role="radiogroup"] {
    gap: 10px;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. SESSION STATE & TELEMETRY
# ==========================================
if "cart" not in st.session_state:
    st.session_state.cart = []
if "events" not in st.session_state:
    st.session_state.events = [
        {"Time": datetime.now().strftime("%H:%M:%S"), "Event": "landing_page_view", "Context": "utm_source=instagram | Editorial Storefront"}
    ]
if "recommended_size" not in st.session_state:
    st.session_state.recommended_size = "L — Relaxed Drop"
if "otp_verified" not in st.session_state:
    st.session_state.otp_verified = False
if "generated_otp" not in st.session_state:
    st.session_state.generated_otp = str(random.randint(1000, 9999))
if "fan_points" not in st.session_state:
    st.session_state.fan_points = 450
if "orders_log" not in st.session_state:
    st.session_state.orders_log = []

def log_event(event_name: str, context: str):
    st.session_state.events.append({
        "Time": datetime.now().strftime("%H:%M:%S"),
        "Event": event_name,
        "Context": context
    })

utm_source = st.query_params.get("utm_source", "instagram")
GA_MEASUREMENT_ID = "G-NNN9RD8C0S"

components.html(
    f"""
    <script async src="https://www.googletagmanager.com/gtag/js?id={GA_MEASUREMENT_ID}"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      gtag('js', new Date());
      gtag('config', '{GA_MEASUREMENT_ID}', {{
        'page_title': 'The Souled Store Editorial Revamp',
        'page_location': 'https://souled-store-editorial.streamlit.app/?utm_source={utm_source}&utm_medium=social'
      }});
    </script>
    """,
    height=0,
    width=0
)
# ==========================================
# 4. CURATED LOOKBOOK CATALOG
# ==========================================
CATALOG = [
    {
        "id": "TSS-01",
        "universe": "DC Comics",
        "title": "Gotham Nocturne Heavy Tee",
        "fabric": "260 GSM Combed French Terry • Puff Ink",
        "price": 1299,
        "badge": "LIMITED PIECES MADE",
        "img": "https://images.unsplash.com/photo-1583743814966-8936f5b7be1a?auto=format&fit=crop&w=900&q=85"
    },
    {
        "id": "TSS-02",
        "universe": "Anime",
        "title": "Shibuya Eclipse Drop Hoodie",
        "fabric": "400 GSM Loopback Fleece • Tonal Stitch",
        "price": 2199,
        "badge": "ARCHIVE EDITION 04",
        "img": "https://images.unsplash.com/photo-1556821840-3a63f95609a7?auto=format&fit=crop&w=900&q=85"
    },
    {
        "id": "TSS-03",
        "universe": "Marvel",
        "title": "Symbiote Noir Mesh Jersey",
        "fabric": "Breathable Jacquard Knit • Member Drop",
        "price": 1599,
        "badge": "MEMBERS GET FIRST ACCESS",
        "img": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?auto=format&fit=crop&w=900&q=85"
    },
    {
        "id": "TSS-04",
        "universe": "Originals",
        "title": "Monolith Parachute Cargo",
        "fabric": "Matte Cotton-Nylon Ripstop • Articulated Knee",
        "price": 1899,
        "badge": "10% APP CASHBACK",
        "img": "https://images.unsplash.com/photo-1552902865-b72c031ac5ea?auto=format&fit=crop&w=900&q=85"
    }
]

# ==========================================
# 5. LUXURY TOP NAVIGATION HEADER
# ==========================================
st.markdown(f"""
<div class="nav-strip">
    <div>
        <div class="brand-wordmark">THE SOULED STORE</div>
        <div class="kicker" style="margin-top:2px;">EDITORIAL FANDOM ARCHIVE • MBA561B PROTOTYPE</div>
    </div>
    <div style="display:flex; gap:14px; align-items:center;">
        <span class="nav-pill">DPDP COMPLIANT • ZERO PII</span>
        <span class="nav-pill">SOURCE: {utm_source.upper()}</span>
        <span class="nav-pill" style="background:#111111; color:#F7F5F0;">BAG ({len(st.session_state.cart)}) • {st.session_state.fan_points} COINS</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ==========================================
# 6. NAVIGATION TABS
# ==========================================
tab_lookbook, tab_fit, tab_checkout, tab_closet, tab_analytics = st.tabs([
    "01. THE LOOKBOOK",
    "02. SMART FIT ENGINE",
    "03. CHECKOUT & UPI NUDGE",
    "04. FAN CLOSET VAULT",
    "05. LIVE BI & TELEMETRY"
])

# ------------------------------------------
# TAB 1: EDITORIAL LOOKBOOK
# ------------------------------------------
with tab_lookbook:
    st.markdown("""
    <div class="hero-grid">
        <div class="hero-left">
            <div>
                <span class="kicker">AUTUMN / WINTER ARCHIVE • IDENTITY-FIRST STREETWEAR</span>
                <h1 class="hero-headline">Curated Universes.<br><i>Precision</i> Silhouette.</h1>
                <p class="hero-copy">
                    Re-engineering D2C pop-culture retail from the ground up. Browse uncluttered fandom capsules, calibrate your exact oversized drape with our Smart Fit Engine, and unlock flat ₹100 Prepaid UPI privileges.
                </p>
            </div>
            <div class="hero-metrics-bar">
                <div>
                    <div class="kicker">ACTIVE FIT PROFILE</div>
                    <div class="serif-display" style="font-size:1.55rem; margin-top:4px;">""" + st.session_state.recommended_size + """</div>
                </div>
                <div>
                    <div class="kicker">PREPAID PRIVILEGE</div>
                    <div class="serif-display" style="font-size:1.55rem; margin-top:4px;">Flat ₹100 Off UPI</div>
                </div>
                <div>
                    <div class="kicker">RETURN REDUCTION</div>
                    <div class="serif-display" style="font-size:1.55rem; margin-top:4px;">-28.4% Size Risk</div>
                </div>
            </div>
        </div>
        <div class="hero-right">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <span class="kicker" style="color:#C68B3C;">FEATURED CAPSULE 01</span>
                <span class="kicker" style="color:#A8A298;">GOTHAM NOCTURNE</span>
            </div>
            <div class="hero-arch-preview">
                <img src="https://images.unsplash.com/photo-1583743814966-8936f5b7be1a?auto=format&fit=crop&w=900&q=85" alt="Featured Drop">
            </div>
            <div style="display:flex; justify-content:space-between; align-items:flex-end;">
                <div>
                    <div class="serif-display" style="font-size:1.65rem;">Heavyweight 260 GSM</div>
                    <div style="font-size:0.78rem; color:#A8A298; margin-top:3px;">Calibrated via Smart Fit Engine</div>
                </div>
                <div class="serif-display" style="font-size:1.65rem;">₹1,299</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Universe Filter Strip
    f1, f2 = st.columns([2, 2])
    with f1:
        universe = st.radio(
            "SELECT UNIVERSE",
            ["All Capsules", "DC Comics", "Anime", "Marvel", "Originals"],
            horizontal=True
        )
    with f2:
        st.markdown(
            f"<div style='text-align:right; padding-top:26px;'><span class='kicker'>SHOWING CURATED EDITS • SIZED FOR {st.session_state.recommended_size.upper()}</span></div>",
            unsafe_allow_html=True
        )

    st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)

    items = CATALOG if universe == "All Capsules" else [p for p in CATALOG if p["universe"] == universe]
    cols = st.columns(len(items), gap="large")

    for idx, item in enumerate(items):
        with cols[idx]:
            st.markdown(f"""
            <div class="lookbook-card">
                <div class="arch-img-wrap">
                    <img src="{item['img']}" alt="{item['title']}">
                </div>
                <span class="drop-pill">{item['badge']}</span>
                <div class="kicker" style="margin-top:2px;">{item['universe']}</div>
                <div class="serif-display" style="font-size:1.65rem; margin:6px 0 6px 0; color:#111111;">{item['title']}</div>
                <div style="font-size:0.8rem; color:#6E6A63; margin-bottom:14px;">{item['fabric']}</div>
                <div style="display:flex; justify-content:space-between; align-items:center; border-top:1px solid #DFDBD2; padding-top:12px;">
                    <span style="font-size:1.05rem; font-weight:600;">₹{item['price']:,}</span>
                    <span class="kicker">INCL. TAXES</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"ADD TO BAG — SIZE {st.session_state.recommended_size.split()[0]}", key=f"bag_{item['id']}"):
                st.session_state.cart.append({**item, "selected_size": st.session_state.recommended_size})
                log_event("add_to_cart", f"{item['title']} ({st.session_state.recommended_size})")
                st.toast(f"Added {item['title']} to your bag.")

# ------------------------------------------
# TAB 2: SMART FIT ENGINE
# ------------------------------------------
with tab_fit:
    st.markdown("""
    <div class="editorial-callout">
        <span class="kicker" style="color:#B8332A;">FRICTION 01 SOLUTION • MOFU SIZING CALIBRATION</span>
        <div class="serif-display" style="font-size:2.4rem; margin:6px 0;">Smart Fit Engine & Drape Comparator</div>
        <p style="font-size:0.9rem; color:#6E6A63; margin:0;">
            Auditing 2,537 orders proved <b>Size Mismatch</b> is the #1 return driver (69 cases). Calibrate body proportions against garment chest measurements before checkout.
        </p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2 = st.columns([1.15, 1], gap="large")
    with c1:
        st.markdown('<div class="kicker" style="margin-bottom:12px;">01 / CALIBRATE MEASUREMENTS</div>', unsafe_allow_html=True)
        h_cm = st.slider("Height (cm)", 150, 198, 175)
        w_kg = st.slider("Weight (kg)", 45, 115, 70)
        silhouette = st.select_slider(
            "Desired Drape Silhouette",
            options=["Tailored True-to-Size", "Signature Oversized Drop", "Boxy Editorial Drape"],
            value="Signature Oversized Drop"
        )
        ref_chest = st.slider("Your Favorite Tee Chest Width (inches)", 36, 50, 42)

        bmi = w_kg / ((h_cm / 100) ** 2)
        base = "S" if bmi < 20.5 else ("M" if bmi < 24.5 else ("L" if bmi < 28.0 else "XL"))
        sizes = ["S", "M", "L", "XL", "XXL"]
        idx = sizes.index(base)
        if silhouette == "Boxy Editorial Drape" and idx < 4:
            final_sz = sizes[idx + 1]
        elif silhouette == "Tailored True-to-Size" and idx > 0:
            final_sz = sizes[idx - 1]
        else:
            final_sz = base

        chest_map = {"S": 40, "M": 42, "L": 44, "XL": 46, "XXL": 48}
        g_chest = chest_map[final_sz]
        ease = g_chest - ref_chest

        st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)
        if st.button("APPLY FIT PROFILE ACROSS STOREFRONT"):
            st.session_state.recommended_size = f"{final_sz} — {silhouette.split()[0]}"
            log_event("smart_fit_calculated", f"{h_cm}cm / {w_kg}kg -> {st.session_state.recommended_size}")
            st.success(f"Profile updated to **{st.session_state.recommended_size}**.")

    with c2:
        st.markdown(f"""
        <div class="obsidian-card">
            <span class="kicker" style="color:#C68B3C;">PRECISION FIT DIAGNOSTIC</span>
            <div class="serif-display" style="font-size:3.8rem; margin:14px 0;">Size {final_sz}</div>
            <p style="font-size:0.9rem; color:#D5D0C5; line-height:1.7;">
                <b>Garment Chest:</b> {g_chest}" (vs. Your Reference Tee: {ref_chest}")<br>
                <b>Drape Ease Allowance:</b> {ease:+d} inches ({'Relaxed drop-shoulder silhouette' if ease >= 2 else 'Clean structured fit'})<br>
                <b>Projected Return Reduction:</b> -28.4% size-mismatch probability
            </p>
            <div style="border-top:1px solid rgba(255,255,255,0.15); margin:22px 0; padding-top:18px;">
                <span class="kicker" style="color:#9E988E;">GARMENT SPECIFICATION MATRIX</span>
                <table style="width:100%; font-size:0.82rem; margin-top:12px; color:#F7F5F0; border-collapse:collapse;">
                    <tr style="border-bottom:1px solid rgba(255,255,255,0.12); color:#9E988E;">
                        <td style="padding:6px 0;">SIZE</td><td>CHEST</td><td>LENGTH</td><td>SHOULDER</td>
                    </tr>
                    <tr><td style="padding:6px 0;">M</td><td>42"</td><td>28.5"</td><td>20.5"</td></tr>
                    <tr style="color:#C68B3C; font-weight:600;"><td style="padding:6px 0;">{final_sz} (RECOMMENDED)</td><td>{g_chest}"</td><td>29.5"</td><td>21.5"</td></tr>
                    <tr><td style="padding:6px 0;">XL</td><td>46"</td><td>30.5"</td><td>22.5"</td></tr>
                </table>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ------------------------------------------
# TAB 3: CHECKOUT & PREPAID UPI NUDGE
# ------------------------------------------
with tab_checkout:
    left_col, right_col = st.columns([1.15, 1], gap="large")

    with left_col:
        st.markdown("""
        <div class="editorial-callout">
            <span class="kicker" style="color:#C68B3C;">FRICTION 02 SOLUTION • BOFU PREPAID INCENTIVE</span>
            <div class="serif-display" style="font-size:2.1rem; margin:4px 0;">Prepaid UPI vs. COD Comparator</div>
            <p style="font-size:0.86rem; color:#6E6A63; margin:0;">
                Designed to shift order mix from 60% COD to 65%+ Prepaid UPI, eliminating 20–25% RTO reverse-logistics losses.
            </p>
        </div>
        """, unsafe_allow_html=True)

        if not st.session_state.cart:
            st.info("Your bag is empty — previewing checkout with a ₹1,599 archive item (or add items in **01. THE LOOKBOOK**).")
            subtotal = 1599
        else:
            for i, item in enumerate(st.session_state.cart):
                st.markdown(f"**0{i+1}. {item['title']}** — `{item['selected_size']}` — ₹{item['price']:,}")
            subtotal = sum(x["price"] for x in st.session_state.cart)

        pay_choice = st.radio(
            "CHOOSE PAYMENT INSTRUMENT",
            [
                "Prepaid UPI (Instant ₹100 Off + Priority Dispatch + 2X Soul Coins)",
                "Cash on Delivery (₹50 COD Handling Fee + Mandatory WhatsApp OTP)"
            ]
        )
        is_upi = pay_choice.startswith("Prepaid")
        net_payable = max(0, subtotal - 100) if is_upi else subtotal + 50

        p1, p2 = st.columns(2)
        with p1:
            st.markdown(f"""
            <div style="background:#FFFFFF; border:{'2px solid #111111' if is_upi else '1px solid #DFDBD2'}; padding:20px;">
                <span class="kicker" style="color:#1E7E34;">RECOMMENDED • PREPAID UPI</span>
                <div class="serif-display" style="font-size:2.2rem; margin:6px 0;">₹{max(0, subtotal - 100):,}</div>
                <div style="font-size:0.8rem; color:#6E6A63;">Flat <b>-₹100 instant UPI privilege</b> & zero handling charges.</div>
            </div>
            """, unsafe_allow_html=True)
        with p2:
            st.markdown(f"""
            <div style="background:#FFFFFF; border:{'2px solid #B8332A' if not is_upi else '1px solid #DFDBD2'}; padding:20px;">
                <span class="kicker" style="color:#B8332A;">CASH ON DELIVERY</span>
                <div class="serif-display" style="font-size:2.2rem; margin:6px 0;">₹{subtotal + 50:,}</div>
                <div style="font-size:0.8rem; color:#6E6A63;">Includes <b>+₹50 COD fee</b> & 4-digit intent verification.</div>
            </div>
            """, unsafe_allow_html=True)

    with right_col:
        st.markdown("""
        <div class="editorial-callout">
            <span class="kicker" style="color:#B8332A;">FRICTION 03 SOLUTION • POST-PURCHASE RTO GATE</span>
            <div class="serif-display" style="font-size:2.1rem; margin:4px 0;">WhatsApp OTP Verification</div>
            <p style="font-size:0.86rem; color:#6E6A63; margin:0;">
                4-digit intent filter before COD dispatch (ephemeral session validation; zero PII stored).
            </p>
        </div>
        """, unsafe_allow_html=True)

        if not is_upi:
            st.caption(f"Simulated WhatsApp Code: **{st.session_state.generated_otp}**")
            code_in = st.text_input("Enter 4-Digit Intent Code", max_chars=4, placeholder="e.g. 4821")
            if st.button("VERIFY WHATSAPP OTP"):
                if code_in == st.session_state.generated_otp:
                    st.session_state.otp_verified = True
                    log_event("whatsapp_otp_verified", "COD intent confirmed")
                    st.success("Intent verified. COD checkout unlocked.")
                else:
                    st.error("Code mismatch. Enter the 4-digit code shown above.")
        else:
            st.success("Prepaid UPI active — Instant verification bypassed (+150 Soul Coins).")

        st.markdown("<div style='height:14px;'></div>", unsafe_allow_html=True)
        if st.button("COMPLETE DEMO ORDER", disabled=not (is_upi or st.session_state.otp_verified)):
            oid = f"TSS-{random.randint(10000, 99999)}"
            st.session_state.orders_log.append({
                "Order ID": oid,
                "Time": datetime.now().strftime("%H:%M:%S"),
                "Method": "Prepaid UPI" if is_upi else "COD (Verified)",
                "Net Amount (₹)": net_payable,
                "Fit": st.session_state.recommended_size
            })
            st.session_state.fan_points += (150 if is_upi else 50)
            st.session_state.cart = []
            log_event("demo_order_completed", f"{oid} | ₹{net_payable}")
            st.balloons()
            st.success(f"Order **{oid}** logged for ₹{net_payable:,}.")

# ------------------------------------------
# TAB 4: FAN CLOSET VAULT
# ------------------------------------------
with tab_closet:
    st.markdown("""
    <div class="editorial-callout">
        <span class="kicker" style="color:#C68B3C;">RETENTION ENGINE • ZERO-CAC LOYALTY LOOP</span>
        <div class="serif-display" style="font-size:2.4rem; margin:6px 0;">Fan Closet Vault & Soul Coin Tier</div>
        <p style="font-size:0.9rem; color:#6E6A63; margin:0;">
            Gamified multi-universe collection tracker + 10% App Migration Cashback loop to lift 30-day owned retention.
        </p>
    </div>
    """, unsafe_allow_html=True)

    m1, m2, m3 = st.columns(3)
    m1.metric("Soul Coin Balance", f"{st.session_state.fan_points} Coins", "+150 Prepaid Bonus")
    m2.metric("Universes Collected", "3 / 4", "DC • Anime • Marvel")
    m3.metric("App Migration Reward", "10% Cashback", "Code: SOULEDAPP10")

    st.progress(0.75, text="75% toward 'Archive Founder' status (Unlocks early member drops)")
    if st.button("CLAIM +100 APP REFERRAL COINS"):
        st.session_state.fan_points += 100
        log_event("fan_closet_bonus", "+100 Soul Coins claimed")
        st.success("+100 Soul Coins credited.")

# ------------------------------------------
# TAB 5: LIVE BI & TELEMETRY
# ------------------------------------------
with tab_analytics:
    st.markdown('<span class="kicker">INTEGRATED COURSE ANALYTICS • UNITS II, III & V</span>', unsafe_allow_html=True)
    st.markdown('<div class="serif-display" style="font-size:2.4rem; margin:4px 0 18px 0;">Omnichannel Telemetry & Commercial Baseline</div>', unsafe_allow_html=True)

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("IG Campaign Views (Actual)", "194", "+100% Follower Growth (16)")
    k2.metric("Carousel Engagement (Actual)", "66.7%", "28 Interactions / 42 Views")
    k3.metric("Sales Baseline Net Rev (Synthetic)", "₹52.61 L", "2,537 Order Lines")
    k4.metric("#1 Return Driver (Synthetic)", "Size Mismatch", "69 Cases (28.5% of Returns)")

    st.markdown("---")
    b1, b2 = st.columns(2, gap="large")
    with b1:
        st.markdown('<div class="kicker" style="margin-bottom:10px;">LIVE STOREFRONT SESSION STREAM (ACTUAL)</div>', unsafe_allow_html=True)
        st.dataframe(pd.DataFrame(st.session_state.events), use_container_width=True, hide_index=True)
        if st.session_state.orders_log:
            st.markdown('<div class="kicker" style="margin:14px 0 8px 0;">LIVE DEMO ORDERS LOGGED</div>', unsafe_allow_html=True)
            st.dataframe(pd.DataFrame(st.session_state.orders_log), use_container_width=True, hide_index=True)

    with b2:
        st.markdown('<div class="kicker" style="margin-bottom:10px;">COMMERCIAL DATASET AUDIT (SYNTHETIC BASELINE)</div>', unsafe_allow_html=True)
        try:
            df = pd.read_csv("the_souled_store_sales_cleaned.csv")
            cat_df = df.groupby("category", as_index=False)["net_sales"].sum().sort_values("net_sales", ascending=False)
            cat_df["Net Sales (₹ Lakhs)"] = (cat_df["net_sales"] / 1e5).round(2)
            st.dataframe(cat_df[["category", "Net Sales (₹ Lakhs)"]], use_container_width=True, hide_index=True)
        except Exception:
            st.dataframe(pd.DataFrame({
                "Category": ["Hoodies & Jackets", "Backpacks & Bags", "Joggers & Pants", "Footwear", "T-Shirts", "Badges & Merch"],
                "Net Sales (₹ Lakhs)": [15.61, 11.40, 10.48, 6.69, 5.88, 2.55]
            }), use_container_width=True, hide_index=True)
