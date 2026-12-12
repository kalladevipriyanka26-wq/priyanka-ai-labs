"""Priyanka AI Labs - portfolio landing page (Streamlit).

Run locally:   streamlit run app.py
"""
import base64
from pathlib import Path
from urllib.parse import quote

import streamlit as st

# ----------------------------------------------------------------------------
# EDIT THESE
# ----------------------------------------------------------------------------
BRAND = "Priyanka AI Labs"
OWNER = "Devi Priyanka"
WHATSAPP_NUMBER = "919490288768"  # country code 91 + number, no + or spaces
DISPLAY_NUMBER = "+91 94902 88768"
DEFAULT_MESSAGE = "Hi Priyanka AI Labs! I want a 24/7 WhatsApp AI agent for my business."

IMG_DIR = Path(__file__).parent / "images"

st.set_page_config(
    page_title=f"{BRAND} | 24/7 WhatsApp AI Agents for Small Businesses",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def wa_link(text: str = DEFAULT_MESSAGE) -> str:
    return f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(text)}"


@st.cache_data(show_spinner=False)
def img_uri(stem: str) -> str:
    """Return a base64 data-URI for images/<stem>.(png|jpg|jpeg|webp); '' if missing."""
    for ext, mime in (("jpg", "jpeg"), ("jpeg", "jpeg"), ("png", "png"), ("webp", "webp")):
        p = IMG_DIR / f"{stem}.{ext}"
        if p.exists():
            return f"data:image/{mime};base64," + base64.b64encode(p.read_bytes()).decode()
    return ""


# ----------------------------------------------------------------------------
# STYLES
# ----------------------------------------------------------------------------
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700;800&display=swap');

:root{
  --navy:#080e26; --navy2:#101a45; --violet:#7c3aed; --teal:#00c8aa;
  --wa:#25d366; --ink:#0f172a; --muted:#5b6478; --soft:#f4f6ff;
}
html, body, [class*="css"], .stApp { font-family:'Poppins',sans-serif; }
#MainMenu, footer, header[data-testid="stHeader"] { visibility:hidden; height:0; }
[data-testid="stToolbar"], [data-testid="stDecoration"] { display:none; }
.block-container { padding:0 !important; max-width:100% !important; }
.stApp { background:#ffffff; }
section.main > div { padding-top:0; }
html { scroll-behavior:smooth; }

.wrap{ max-width:1180px; margin:0 auto; padding:0 28px; }
.nav{ position:sticky; top:0; z-index:50; background:rgba(8,14,38,.92); backdrop-filter:blur(10px); }
.nav .wrap{ display:flex; align-items:center; justify-content:space-between; height:68px; }
.logo{ font-weight:800; font-size:21px; color:#fff; letter-spacing:.2px; }
.logo span{ color:var(--teal); }
.nav a{ color:#cfd6ff; text-decoration:none; margin-left:26px; font-size:14.5px; font-weight:500; }
.nav a:hover{ color:#fff; }
.nav a.btn-nav{ background:var(--wa); color:#04210f; padding:9px 18px; border-radius:30px; font-weight:700; }

.hero{ background:radial-gradient(1200px 600px at 80% 0%, #2b1b6b 0%, var(--navy) 60%); color:#fff; padding:76px 0 90px; }
.hero .grid{ display:grid; grid-template-columns:1.05fr .95fr; gap:40px; align-items:center; }
.badge{ display:inline-block; background:rgba(0,200,170,.14); color:#7ff3df; border:1px solid rgba(0,200,170,.4);
  padding:7px 16px; border-radius:30px; font-size:13px; font-weight:600; margin-bottom:20px; }
.hero h1{ font-family:'Playfair Display',serif; font-size:56px; line-height:1.1; margin:0 0 20px; font-weight:800; }
.hero h1 em{ font-style:normal; background:linear-gradient(90deg,#00e0bd,#a78bfa); -webkit-background-clip:text; color:transparent; }
.hero p.lead{ font-size:18px; color:#c8d0f5; line-height:1.7; max-width:540px; margin:0 0 30px; }
.cta-row{ display:flex; gap:14px; flex-wrap:wrap; }
.btn{ display:inline-flex; align-items:center; gap:10px; padding:15px 28px; border-radius:40px; font-weight:700;
  font-size:16px; text-decoration:none; transition:transform .15s, box-shadow .15s; }
.btn:hover{ transform:translateY(-2px); }
.btn-wa{ background:var(--wa); color:#032a12 !important; box-shadow:0 10px 30px rgba(37,211,102,.35); }
.btn-ghost{ border:1.5px solid rgba(255,255,255,.35); color:#fff !important; }
.hero img{ width:100%; border-radius:26px; box-shadow:0 30px 80px rgba(0,0,0,.5); }
.trust{ display:flex; gap:28px; margin-top:34px; color:#aeb8ee; font-size:14px; flex-wrap:wrap; }
.trust b{ color:#fff; font-size:22px; display:block; }

section.sec{ padding:84px 0; }
.sec.alt{ background:var(--soft); }
.eyebrow{ color:var(--violet); font-weight:700; letter-spacing:2px; font-size:13px; text-transform:uppercase; }
.sec h2{ font-family:'Playfair Display',serif; font-size:40px; color:var(--ink); margin:10px 0 14px; line-height:1.2; }
.sec p.sub{ color:var(--muted); font-size:17px; max-width:640px; line-height:1.7; margin:0 0 44px; }
.center{ text-align:center; } .center p.sub{ margin-left:auto; margin-right:auto; }

.cards{ display:grid; grid-template-columns:repeat(3,1fr); gap:26px; }
.card{ background:#fff; border-radius:22px; overflow:hidden; box-shadow:0 12px 40px rgba(20,30,80,.10); transition:transform .2s, box-shadow .2s; }
.card:hover{ transform:translateY(-6px); box-shadow:0 22px 50px rgba(20,30,80,.18); }
.card img{ width:100%; height:190px; object-fit:cover; display:block; }
.card .body{ padding:22px 24px 26px; }
.card h3{ margin:0 0 8px; font-size:20px; color:var(--ink); }
.card p{ margin:0; color:var(--muted); font-size:14.5px; line-height:1.65; }

.steps{ display:grid; grid-template-columns:repeat(3,1fr); gap:26px; }
.step{ background:#fff; border-radius:22px; padding:32px 28px; box-shadow:0 10px 34px rgba(20,30,80,.08); border-top:5px solid var(--violet); }
.step:nth-child(2){ border-top-color:var(--teal); } .step:nth-child(3){ border-top-color:var(--wa); }
.step .n{ font-size:44px; font-weight:800; color:#e3e7ff; }
.step h3{ margin:4px 0 8px; font-size:20px; color:var(--ink); }
.step p{ margin:0; color:var(--muted); line-height:1.65; font-size:15px; }

.feat{ display:grid; grid-template-columns:repeat(4,1fr); gap:20px; }
.feat div{ background:#fff; border-radius:18px; padding:26px 22px; box-shadow:0 8px 28px rgba(20,30,80,.07); }
.feat .ic{ font-size:30px; } .feat h4{ margin:10px 0 6px; color:var(--ink); font-size:17px; }
.feat p{ margin:0; color:var(--muted); font-size:14px; line-height:1.6; }

.about{ display:grid; grid-template-columns:.8fr 1.2fr; gap:50px; align-items:center; }
.about img{ width:100%; border-radius:28px; box-shadow:0 24px 60px rgba(60,30,120,.3); }
.pills span{ display:inline-block; background:#ece8ff; color:#4c2bb5; padding:8px 16px; border-radius:30px; font-size:13.5px; font-weight:600; margin:0 8px 10px 0; }

.contact-band{ background:linear-gradient(135deg,#0b1233,#2b1b6b); color:#fff; padding:84px 0 40px; }
.contact-band h2{ font-family:'Playfair Display',serif; font-size:42px; margin:0 0 12px; }
.contact-band p{ color:#c8d0f5; font-size:17px; line-height:1.7; }
.numberbox{ display:inline-block; margin-top:14px; background:rgba(255,255,255,.08); border:1px solid rgba(255,255,255,.2);
  padding:14px 24px; border-radius:16px; font-size:22px; font-weight:700; letter-spacing:1px; }
.foot{ text-align:center; color:#8c97d6; font-size:13.5px; padding:36px 0 10px; }

.float-wa{ position:fixed; right:22px; bottom:22px; z-index:999; width:62px; height:62px; border-radius:50%;
  background:var(--wa); display:flex; align-items:center; justify-content:center; box-shadow:0 10px 30px rgba(37,211,102,.55);
  animation:pulse 2s infinite; text-decoration:none; }
.float-wa svg{ width:34px; height:34px; fill:#fff; }
@keyframes pulse{ 0%{box-shadow:0 0 0 0 rgba(37,211,102,.6);} 70%{box-shadow:0 0 0 20px rgba(37,211,102,0);} 100%{box-shadow:0 0 0 0 rgba(37,211,102,0);} }

/* Streamlit form inside the dark band */
div[data-testid="stForm"]{ background:#fff; border:none; border-radius:24px; padding:30px 28px; box-shadow:0 24px 60px rgba(0,0,0,.35); }
div[data-testid="stForm"] label p{ color:#0f172a; font-weight:600; }
div[data-testid="stFormSubmitButton"] button{ background:var(--wa); color:#032a12; font-weight:700; border:none; border-radius:30px; padding:10px 26px; width:100%; }
div[data-testid="stFormSubmitButton"] button:hover{ background:#1fbe5b; color:#032a12; border:none; }
div[data-testid="stLinkButton"] a{ background:var(--wa) !important; color:#032a12 !important; font-weight:700; border-radius:30px; border:none; padding:12px 26px; }

@media (max-width: 900px){
  .hero .grid, .about{ grid-template-columns:1fr; }
  .cards, .steps{ grid-template-columns:1fr; }
  .feat{ grid-template-columns:1fr 1fr; }
  .hero h1{ font-size:38px; } .sec h2{ font-size:30px; }
  .nav a:not(.btn-nav){ display:none; }
}
</style>
""",
    unsafe_allow_html=True,
)

WA_ICON = '<svg viewBox="0 0 32 32"><path d="M16.003 3C8.83 3 3 8.83 3 16c0 2.29.6 4.52 1.74 6.49L3 29l6.7-1.72A12.94 12.94 0 0 0 16 29c7.17 0 13-5.83 13-13S23.17 3 16.003 3zm0 23.6c-1.95 0-3.86-.53-5.53-1.52l-.4-.24-3.98 1.02 1.06-3.88-.26-.4A10.56 10.56 0 0 1 5.4 16c0-5.84 4.76-10.6 10.6-10.6S26.6 10.16 26.6 16s-4.76 10.6-10.6 10.6zm5.82-7.93c-.32-.16-1.89-.93-2.18-1.04-.29-.1-.5-.16-.72.16-.21.32-.82 1.04-1 1.25-.19.21-.37.24-.69.08-.32-.16-1.35-.5-2.57-1.58-.95-.85-1.59-1.9-1.78-2.22-.19-.32-.02-.49.14-.65.14-.14.32-.37.48-.56.16-.19.21-.32.32-.53.1-.21.05-.4-.03-.56-.08-.16-.72-1.73-.98-2.37-.26-.62-.52-.54-.72-.55h-.61c-.21 0-.56.08-.85.4-.29.32-1.12 1.1-1.12 2.67s1.15 3.1 1.31 3.31c.16.21 2.26 3.45 5.47 4.84.76.33 1.36.53 1.82.68.77.24 1.46.21 2.01.13.61-.09 1.89-.77 2.15-1.52.27-.75.27-1.39.19-1.52-.08-.13-.29-.21-.61-.37z"/></svg>'

# ----------------------------------------------------------------------------
# NAV + HERO
# ----------------------------------------------------------------------------
hero = img_uri("hero")
st.markdown(
    f"""
<div class="nav"><div class="wrap">
<div class="logo">🤖 Priyanka <span>AI Labs</span></div>
<div><a href="#industries">Industries</a><a href="#how">How it works</a><a href="#about">About</a><a href="#contact">Contact</a><a class="btn-nav" href="{wa_link()}" target="_blank">Chat on WhatsApp</a></div>
</div></div>
<div class="hero"><div class="wrap"><div class="grid">
<div>
<div class="badge">⚡ AI agents for small businesses</div>
<h1>Your business, answering customers <em>24/7 on WhatsApp</em></h1>
<p class="lead">I build smart AI agents that reply to enquiries, book appointments and capture leads while you sleep. Made for restaurants, clinics, beauty parlours, real estate and marketing teams.</p>
<div class="cta-row">
<a class="btn btn-wa" href="{wa_link()}" target="_blank">{WA_ICON.replace('<svg', '<svg width="22" height="22" fill="#032a12"')} Chat on WhatsApp</a>
<a class="btn btn-ghost" href="#how">See how it works</a>
</div>
<div class="trust"><div><b>24/7</b>always online</div><div><b>3 sec</b>average reply</div><div><b>100%</b>on WhatsApp</div></div>
</div>
<div><img src="{hero}" alt="WhatsApp AI agent demo"/></div>
</div></div></div>
""",
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------------
# INDUSTRIES
# ----------------------------------------------------------------------------
INDUSTRIES = [
    ("restaurant", "Restaurants", "Table bookings, menu sharing, order taking and feedback collection, all inside WhatsApp."),
    ("clinic", "Clinics", "Appointment booking, reminders, doctor timings and follow-ups so your front desk stays free."),
    ("beauty", "Beauty Parlours", "Service price lists, slot booking, offer broadcasts and repeat-customer reminders."),
    ("realestate", "Real Estate", "Instant property details, site-visit scheduling and lead qualification around the clock."),
    ("marketing", "Marketing Agencies", "Capture and qualify campaign leads, send follow-ups and hand hot leads to your team."),
]
cards = ""
for stem, title, text in INDUSTRIES:
    cards += f'<div class="card"><img src="{img_uri(stem)}" alt="{title}"/><div class="body"><h3>{title}</h3><p>{text}</p></div></div>'
cards += f'<div class="card" style="background:linear-gradient(135deg,#25d366,#0fa958);color:#fff"><div class="body" style="padding:60px 28px"><h3 style="color:#fff;font-size:24px">Any other small business</h3><p style="color:#eafff2">Salons, gyms, tutors, shops, travel agents. If customers message you, an agent can help.</p><br><a class="btn" style="background:#fff;color:#0a6b37!important" href="{wa_link("Hi! I have a different type of business and need a WhatsApp AI agent.")}" target="_blank">Tell me about yours</a></div></div>'

st.markdown(
    f"""
<section class="sec" id="industries"><div class="wrap">
<div class="center"><div class="eyebrow">Who I build for</div><h2>AI agents made for local businesses</h2>
<p class="sub">No big IT team needed. I set up the agent, train it on your services and prices, and connect it to your WhatsApp Business number.</p></div>
<div class="cards">{cards}</div>
</div></section>
""",
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------------
# HOW IT WORKS + FEATURES
# ----------------------------------------------------------------------------
st.markdown(
    """
<section class="sec alt" id="how"><div class="wrap">
<div class="center"><div class="eyebrow">Simple process</div><h2>From first chat to live agent</h2>
<p class="sub">Three easy steps. You explain your business, I build and test, and your agent goes live.</p></div>
<div class="steps">
<div class="step"><div class="n">01</div><h3>Tell me about your business</h3><p>Share your services, prices, timings and common customer questions on a quick WhatsApp chat.</p></div>
<div class="step"><div class="n">02</div><h3>I build and train your agent</h3><p>Your AI agent learns your business and is tested with real customer-style questions.</p></div>
<div class="step"><div class="n">03</div><h3>Go live on WhatsApp</h3><p>Customers message your number and get instant, friendly answers day and night.</p></div>
</div>
<br><br>
<div class="feat">
<div><div class="ic">💬</div><h4>Instant replies</h4><p>No more missed messages after business hours.</p></div>
<div><div class="ic">📅</div><h4>Auto booking</h4><p>Appointments, tables and site visits scheduled for you.</p></div>
<div><div class="ic">🎯</div><h4>Lead capture</h4><p>Name, need and phone number saved from every chat.</p></div>
<div><div class="ic">🗣️</div><h4>Local languages</h4><p>Can talk to customers in English, Telugu, Hindi and more.</p></div>
</div>
</div></section>
""",
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------------
# ABOUT
# ----------------------------------------------------------------------------
st.markdown(
    f"""
<section class="sec" id="about"><div class="wrap"><div class="about">
<div><img src="{img_uri('about')}" alt="{OWNER}"/></div>
<div>
<div class="eyebrow">About me</div>
<h2>Hi, I'm {OWNER}</h2>
<p class="sub" style="margin-bottom:22px">I'm an AI agent developer and the founder of {BRAND}. I love turning repetitive customer conversations into friendly automated agents so small business owners can focus on their craft instead of their phone.</p>
<div class="pills"><span>AI Agents</span><span>WhatsApp Business</span><span>Python</span><span>Streamlit</span><span>Automation</span><span>Prompt Engineering</span></div>
</div></div></div></section>
""",
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------------
# CONTACT (form -> WhatsApp)
# ----------------------------------------------------------------------------
st.markdown(
    f"""
<div class="contact-band" id="contact"><div class="wrap">
<div class="eyebrow" style="color:#7ff3df">Let's talk</div>
<h2>Get your 24/7 WhatsApp agent</h2>
<p>Fill the short form and tap the button. It opens WhatsApp with your message ready to send to me.</p>
<div class="numberbox">📞 {DISPLAY_NUMBER}</div>
</div></div>
""",
    unsafe_allow_html=True,
)

left, mid, right = st.columns([1, 2.2, 1])
with mid:
    st.markdown("<div style='margin-top:-30px'></div>", unsafe_allow_html=True)
    with st.form("lead_form"):
        name = st.text_input("Your name")
        biz_type = st.selectbox(
            "Business type",
            ["Restaurant", "Clinic", "Beauty Parlour", "Real Estate", "Marketing Agency", "Other"],
        )
        biz_name = st.text_input("Business name")
        need = st.text_area("What do you want the agent to do?", height=90)
        submitted = st.form_submit_button("Prepare my WhatsApp message")

    if submitted:
        if not name.strip():
            st.warning("Please enter your name.")
        else:
            msg = (
                f"Hi {BRAND}! My name is {name.strip()}.\n"
                f"Business: {biz_name.strip() or '-'} ({biz_type})\n"
                f"I need: {need.strip() or 'A 24/7 WhatsApp AI agent'}"
            )
            st.success("Done! Tap the button to send this on WhatsApp.")
            st.link_button("Open WhatsApp and send", wa_link(msg), use_container_width=True)

    st.link_button("Or chat directly on WhatsApp", wa_link(), use_container_width=True)

st.markdown(
    f"""
<div style="background:linear-gradient(135deg,#0b1233,#2b1b6b);margin-top:50px"><div class="foot">© 2026 {BRAND} · Built by {OWNER} · WhatsApp {DISPLAY_NUMBER}</div></div>
<a class="float-wa" href="{wa_link()}" target="_blank" aria-label="Chat on WhatsApp">{WA_ICON}</a>
""",
    unsafe_allow_html=True,
)
import streamlit.components.v1 as components

components.html("""
<link href="https://cdn.jsdelivr.net/npm/@n8n/chat/dist/style.css" rel="stylesheet" />
<script type="module">
  import { createChat } from 'https://cdn.jsdelivr.net/npm/@n8n/chat/dist/chat.bundle.es.js';
  createChat({
    webhookUrl: 'https://devipriyanka123.app.n8n.cloud/webhook/fc8197db-3418-4a05-b75a-42549c5e8c21/chat',
    mode: 'window',
    initialMessages: ['హాయ్! నేను Priyanka AI Labs అసిస్టెంట్‌ని 😊']
  });
</script>
""", height=650)
