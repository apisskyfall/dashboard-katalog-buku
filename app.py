import base64
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

# Konfigurasi halaman utama
st.set_page_config(
    page_title="PustakaCeria • Dasbor Katalog Buku",
    page_icon="🌿",
    layout="wide",
)


def format_angka(nilai):
  return f"{int(round(nilai)):,}".replace(",", ".")


def svg_ke_data_uri(svg_str: str) -> str:
  encoded = base64.b64encode(svg_str.strip().encode("utf-8")).decode("utf-8")
  return f"data:image/svg+xml;base64,{encoded}"


def cari_foto_ghibli():
  folder_prioritas = [
      Path("."),
      Path("assets"),
      Path("images"),
      Path("img"),
      Path("data"),
      Path.home() / "Downloads",
      Path.home() / "Pictures",
      Path.home() / "Desktop",
  ]
  nama_eksak = [
      "wallpaperflare.com_wallpaper.jpg",
      "wallpaperflare.com_wallpaper.jpeg",
      "wallpaperflare.com_wallpaper.png",
      "bg_ghibli.jpg",
      "bg_ghibli.png",
      "ghibli.jpg",
  ]
  for folder in folder_prioritas:
    if not folder.exists():
      continue
    for nama in nama_eksak:
      p = folder / nama
      if p.exists() and p.is_file():
        ext = p.suffix.lstrip(".").lower()
        mime = "jpeg" if ext in ["jpg", "jpeg"] else ext
        b64 = base64.b64encode(p.read_bytes()).decode("utf-8")
        return f"data:image/{mime};base64,{b64}", True

  for folder in folder_prioritas:
    if not folder.exists():
      continue
    for pola in ["*wallpaperflare*", "*ghibli*", "*howl*"]:
      for p in folder.glob(pola):
        if p.is_file() and p.suffix.lower() in [
            ".jpg",
            ".jpeg",
            ".png",
            ".webp",
        ]:
          ext = p.suffix.lstrip(".").lower()
          mime = "jpeg" if ext in ["jpg", "jpeg"] else ext
          b64 = base64.b64encode(p.read_bytes()).decode("utf-8")
          return f"data:image/{mime};base64,{b64}", True

  for pola in ["*.jpg", "*.jpeg", "*.png", "*.webp"]:
    for p in Path(".").glob(pola):
      nama_low = p.name.lower()
      if p.is_file() and not any(
          k in nama_low
          for k in ["screenshot", "watermarked", "gemini_generated", "ba.jpg"]
      ):
        ext = p.suffix.lstrip(".").lower()
        mime = "jpeg" if ext in ["jpg", "jpeg"] else ext
        b64 = base64.b64encode(p.read_bytes()).decode("utf-8")
        return f"data:image/{mime};base64,{b64}", True

  return "", False


# ==========================================
# AVATAR PROFIL TEMA GHIBLI (SESUAI GENDER)
# ==========================================
AVATAR_GHIBLI_CEWEK_1 = """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120">
  <defs>
    <linearGradient id="bgF1" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#8ECAE6"/>
      <stop offset="65%" stop-color="#D8F3DC"/>
      <stop offset="100%" stop-color="#95D5B2"/>
    </linearGradient>
  </defs>
  <circle cx="60" cy="60" r="60" fill="url(#bgF1)"/>
  <circle cx="28" cy="30" r="12" fill="#FFFFFF" opacity="0.65"/>
  <circle cx="40" cy="28" r="10" fill="#FFFFFF" opacity="0.65"/>
  <path d="M28 62 Q26 24 60 22 Q94 24 92 62 Q94 88 84 96 L36 96 Q26 88 28 62 Z" fill="#4A3525"/>
  <path d="M52 22 L40 13 L44 26 Z" fill="#E63946"/>
  <path d="M68 22 L80 13 L76 26 Z" fill="#E63946"/>
  <circle cx="60" cy="22" r="4.5" fill="#D62828"/>
  <rect x="53" y="76" width="14" height="14" rx="5" fill="#FCD5CE"/>
  <path d="M26 118 Q30 90 60 88 Q90 90 94 118 Z" fill="#52796F"/>
  <path d="M47 89 L60 101 L73 89 L68 87 L60 94 L52 87 Z" fill="#FFFDF7"/>
  <path d="M38 52 Q38 80 60 82 Q82 80 82 52 Q82 32 60 32 Q38 32 38 52 Z" fill="#FFE5D9"/>
  <path d="M36 52 Q38 28 60 28 Q82 28 84 52 Q76 38 66 43 Q60 36 52 44 Q43 38 36 52 Z" fill="#4A3525"/>
  <ellipse cx="49" cy="56" rx="4.2" ry="5" fill="#2B2D42"/>
  <ellipse cx="71" cy="56" rx="4.2" ry="5" fill="#2B2D42"/>
  <circle cx="47.5" cy="54" r="1.6" fill="#FFFFFF"/>
  <circle cx="69.5" cy="54" r="1.6" fill="#FFFFFF"/>
  <ellipse cx="43" cy="64" rx="4.5" ry="2.5" fill="#F4978E" opacity="0.55"/>
  <ellipse cx="77" cy="64" rx="4.5" ry="2.5" fill="#F4978E" opacity="0.55"/>
  <path d="M55 69 Q60 74 65 69" stroke="#C96A5B" stroke-width="2.2" stroke-linecap="round" fill="none"/>
</svg>
"""

AVATAR_GHIBLI_CEWEK_2 = """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120">
  <defs>
    <linearGradient id="bgF2" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#BDE0FE"/>
      <stop offset="65%" stop-color="#FEF3C7"/>
      <stop offset="100%" stop-color="#A7F3D0"/>
    </linearGradient>
  </defs>
  <circle cx="60" cy="60" r="60" fill="url(#bgF2)"/>
  <circle cx="88" cy="28" r="11" fill="#FFFFFF" opacity="0.7"/>
  <path d="M27 64 Q26 22 60 21 Q94 22 93 64 Q95 96 86 112 L34 112 Q25 96 27 64 Z" fill="#5C4033"/>
  <rect x="53" y="76" width="14" height="14" rx="5" fill="#FCD5CE"/>
  <path d="M25 118 Q30 89 60 88 Q90 89 95 118 Z" fill="#6D9DC5"/>
  <path d="M48 89 L60 103 L72 89 Z" fill="#FFFDF7"/>
  <path d="M38 53 Q38 80 60 82 Q82 80 82 53 Q82 33 60 33 Q38 33 38 53 Z" fill="#FFE5D9"/>
  <path d="M36 53 Q38 29 60 29 Q82 29 84 53 Q74 37 58 43 Q45 38 36 53 Z" fill="#5C4033"/>
  <circle cx="77" cy="40" r="4.5" fill="#FFFFFF"/>
  <circle cx="77" cy="40" r="2" fill="#FACC15"/>
  <ellipse cx="49" cy="57" rx="4.2" ry="4.8" fill="#2B2D42"/>
  <ellipse cx="71" cy="57" rx="4.2" ry="4.8" fill="#2B2D42"/>
  <circle cx="47.5" cy="55" r="1.6" fill="#FFFFFF"/>
  <circle cx="69.5" cy="55" r="1.6" fill="#FFFFFF"/>
  <ellipse cx="43" cy="64" rx="4.5" ry="2.5" fill="#F4978E" opacity="0.55"/>
  <ellipse cx="77" cy="64" rx="4.5" ry="2.5" fill="#F4978E" opacity="0.55"/>
  <path d="M55 69 Q60 73.5 65 69" stroke="#C96A5B" stroke-width="2.2" stroke-linecap="round" fill="none"/>
</svg>
"""

AVATAR_GHIBLI_COWOK = """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120">
  <defs>
    <linearGradient id="bgM1" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#6EB0DC"/>
      <stop offset="68%" stop-color="#BAE6FD"/>
      <stop offset="100%" stop-color="#86EFAC"/>
    </linearGradient>
  </defs>
  <circle cx="60" cy="60" r="60" fill="url(#bgM1)"/>
  <circle cx="30" cy="28" r="12" fill="#FFFFFF" opacity="0.72"/>
  <circle cx="44" cy="26" r="9" fill="#FFFFFF" opacity="0.72"/>
  <rect x="52" y="75" width="16" height="16" rx="5" fill="#F8D3C5"/>
  <path d="M22 118 Q28 89 60 88 Q92 89 98 118 Z" fill="#2B4162"/>
  <path d="M43 89 L60 112 L77 89 L68 87 L60 98 L52 87 Z" fill="#FFFFFF"/>
  <path d="M38 51 Q38 79 60 82 Q82 79 82 51 Q82 31 60 31 Q38 31 38 51 Z" fill="#FDE2D4"/>
  <path d="M32 56 Q31 22 60 20 Q89 22 88 56 Q84 44 77 48 Q72 34 60 42 Q49 34 43 48 Q36 44 32 56 Z" fill="#1E2430"/>
  <path d="M34 45 Q28 54 33 62 Q37 54 38 48 Z" fill="#1E2430"/>
  <path d="M86 45 Q92 54 87 62 Q83 54 82 48 Z" fill="#1E2430"/>
  <path d="M43 49 Q49 46.5 54 49" stroke="#1E2430" stroke-width="2" stroke-linecap="round" fill="none"/>
  <path d="M66 49 Q71 46.5 77 49" stroke="#1E2430" stroke-width="2" stroke-linecap="round" fill="none"/>
  <ellipse cx="49" cy="55.5" rx="3.8" ry="4.4" fill="#1E293B"/>
  <ellipse cx="71" cy="55.5" rx="3.8" ry="4.4" fill="#1E293B"/>
  <circle cx="47.8" cy="54" r="1.4" fill="#FFFFFF"/>
  <circle cx="69.8" cy="54" r="1.4" fill="#FFFFFF"/>
  <path d="M54 69 Q60 73 66 69" stroke="#B86B5B" stroke-width="2.2" stroke-linecap="round" fill="none"/>
</svg>
"""

SVG_BIRDS = """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 160">
  <path d="M25 48 Q35 36 43 47 Q51 36 61 48 Q50 44 43 52 Q36 44 25 48 Z" fill="#FFFFFF" opacity="0.88"/>
  <path d="M185 88 Q194 77 201 87 Q208 77 217 88 Q208 84 201 91 Q194 84 185 88 Z" fill="#FFFFFF" opacity="0.85"/>
  <path d="M285 35 Q297 18 306 33 Q315 18 327 35 Q314 30 306 41 Q298 30 285 35 Z" fill="#FFFFFF" opacity="0.95"/>
</svg>
"""

SVG_BUTTERFLY_ORANGE = """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 60">
  <path d="M30 30 C14 14, 4 28, 20 37 C10 43, 18 53, 30 39 Z" fill="#F58220"/>
  <path d="M30 30 C46 14, 56 28, 40 37 C50 43, 42 53, 30 39 Z" fill="#FFA447"/>
</svg>
"""

SVG_BUTTERFLY_BLUE = """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 60">
  <path d="M30 30 C14 14, 4 28, 20 37 C10 43, 18 53, 30 39 Z" fill="#2B9EB3"/>
  <path d="M30 30 C46 14, 56 28, 40 37 C50 43, 42 53, 30 39 Z" fill="#5BC8DB"/>
</svg>
"""

foto_lokal_uri, ada_foto_lokal = cari_foto_ghibli()
foto_src = (
    foto_lokal_uri
    if ada_foto_lokal
    else "https://images4.alphacoders.com/134/1345029.png"
)

uri_birds = svg_ke_data_uri(SVG_BIRDS)
uri_bf_orange = svg_ke_data_uri(SVG_BUTTERFLY_ORANGE)
uri_bf_blue = svg_ke_data_uri(SVG_BUTTERFLY_BLUE)
uri_av_rizka = svg_ke_data_uri(AVATAR_GHIBLI_CEWEK_1)
uri_av_alifa = svg_ke_data_uri(AVATAR_GHIBLI_CEWEK_2)
uri_av_hafiz = svg_ke_data_uri(AVATAR_GHIBLI_COWOK)

# ==========================================
# 1. CSS FULLSCREEN BACKGROUND + ANIMASI WARNA KOTAK
# ==========================================
st.markdown(
    f"""<style>
@import url('https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;700;800&family=Quicksand:wght@500;600;700&display=swap');

/* PAKSA ROOT STREAMLIT MENAMPILKAN BACKGROUND FULLSCREEN PENUH */
html, body {{
    margin: 0 !important;
    padding: 0 !important;
    width: 100vw !important;
    min-height: 100vh !important;
    overflow-x: hidden !important;
    scroll-behavior: smooth !important;
    background-color: #6DB3E0 !important;
}}

[data-testid="stAppViewContainer"],
.stApp {{
    background-image: url("{foto_src}") !important;
    background-size: cover !important;
    background-position: center bottom !important;
    background-repeat: no-repeat !important;
    background-attachment: fixed !important;
    width: 100vw !important;
    min-height: 100vh !important;
}}

[data-testid="stMain"],
section.main,
[data-testid="stAppViewBlockContainer"],
[data-testid="stHeader"] {{
    background: transparent !important;
}}

html, body, [class*="css"] {{
    font-family: 'Quicksand', sans-serif;
    color: #1E293B;
}}
h1, h2, h3, .brand-name, .hero-title, .box-header-title, .kpi-val, .fun-card-title, .member-name {{
    font-family: 'Baloo 2', cursive, sans-serif !important;
}}

.block-container {{
    position: relative;
    z-index: 2;
    padding-top: 1.1rem;
    padding-bottom: 4.5rem;
    max-width: 1280px;
}}

/* KEYFRAMES ANIMASI PERGESERAN WARNA PASTEL PADA SETIAP KOTAK */
@keyframes pastelColorMorph {{
    0% {{
        background-position: 0% 50%;
        border-color: rgba(255, 255, 255, 0.85);
        box-shadow: 0 8px 24px rgba(30, 41, 59, 0.08);
    }}
    33% {{
        background-position: 50% 100%;
        border-color: rgba(220, 252, 231, 0.92);
        box-shadow: 0 10px 28px rgba(16, 185, 129, 0.12);
    }}
    66% {{
        background-position: 100% 50%;
        border-color: rgba(224, 242, 254, 0.92);
        box-shadow: 0 10px 28px rgba(56, 189, 248, 0.13);
    }}
    100% {{
        background-position: 0% 50%;
        border-color: rgba(255, 255, 255, 0.85);
        box-shadow: 0 8px 24px rgba(30, 41, 59, 0.08);
    }}
}}

@keyframes kpiPastelShift {{
    0%, 100% {{
        background-position: 0% 50%;
        transform: translateY(0px);
    }}
    50% {{
        background-position: 100% 50%;
        transform: translateY(-2px);
    }}
}}

@keyframes birdSoarLeft {{
    0%, 100% {{ transform: translate(0px, 0px); }}
    50%      {{ transform: translate(24px, -12px); }}
}}
@keyframes butterflyDanceA {{
    0%, 100% {{ transform: translate(0px, 0px) rotate(-8deg) scale(1); }}
    35%      {{ transform: translate(20px, -22px) rotate(12deg) scale(1.1); }}
    70%      {{ transform: translate(-10px, -12px) rotate(-10deg) scale(0.95); }}
}}
@keyframes butterflyDanceB {{
    0%, 100% {{ transform: translate(0px, 0px) rotate(6deg) scale(1); }}
    40%      {{ transform: translate(-20px, -18px) rotate(-12deg) scale(1.08); }}
    75%      {{ transform: translate(12px, -24px) rotate(10deg) scale(0.94); }}
}}
@keyframes petalDrift {{
    0%   {{ transform: translate(0px, 0px) rotate(0deg); opacity: 0; }}
    18%  {{ opacity: 0.9; }}
    82%  {{ opacity: 0.85; }}
    100% {{ transform: translate(-250px, -180px) rotate(-220deg); opacity: 0; }}
}}
@keyframes bookHoverBob {{
    0%, 100% {{ transform: translateY(0px); }}
    50%      {{ transform: translateY(-6px); }}
}}

/* Lapisan ornamen angin & kupu-kupu fullscreen di body */
#ghibli-ambient-layer {{
    position: fixed;
    inset: 0;
    width: 100vw;
    height: 100vh;
    z-index: 1;
    pointer-events: none;
    overflow: hidden;
}}
.anim-birds-box {{
    position: absolute;
    top: 20%;
    left: 5%;
    width: 22vw;
    max-width: 310px;
    animation: birdSoarLeft 9.5s ease-in-out infinite;
}}
.anim-bf-1 {{
    position: absolute;
    bottom: 24%;
    left: 38%;
    width: 32px;
    animation: butterflyDanceA 5.8s ease-in-out infinite;
}}
.anim-bf-2 {{
    position: absolute;
    bottom: 20%;
    left: 44%;
    width: 28px;
    animation: butterflyDanceB 6.6s ease-in-out infinite;
}}
.floating-petal {{
    position: absolute;
    border-radius: 60% 40% 70% 30%;
    animation: petalDrift 11s ease-in-out infinite;
}}

/* 1. FLOATING NAVBAR FROSTED GLASS + MOTION WARNA */
.ghibli-glass-navbar {{
    position: sticky;
    top: 12px;
    z-index: 9999;
    background: linear-gradient(125deg, rgba(254, 249, 231, 0.78), rgba(226, 246, 236, 0.76), rgba(224, 242, 254, 0.78), rgba(253, 237, 236, 0.76));
    background-size: 300% 300%;
    animation: pastelColorMorph 12s ease-in-out infinite;
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border: 1.5px solid rgba(255, 255, 255, 0.85);
    border-radius: 22px;
    padding: 10px 22px;
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    margin-bottom: 18px;
}}
.brand-group {{
    display: flex;
    align-items: center;
    gap: 12px;
}}
.brand-icon-box {{
    width: 40px;
    height: 40px;
    background: linear-gradient(135deg, #FDE68A, #FDBA74);
    border: 1.5px solid rgba(255, 255, 255, 0.9);
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.35rem;
    box-shadow: 0 3px 10px rgba(30, 41, 59, 0.08);
    flex-shrink: 0;
}}
.brand-name {{
    font-size: 1.28rem;
    font-weight: 800;
    color: #1E293B;
    margin: 0;
    line-height: 1.05;
}}
.brand-inst {{
    font-size: 0.76rem;
    color: #475569;
    margin: 0;
    font-weight: 600;
}}
.nav-links-row {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 6px;
}}
a.nav-pill {{
    text-decoration: none !important;
    color: #334155 !important;
    font-family: 'Quicksand', sans-serif;
    font-size: 0.88rem;
    font-weight: 700;
    padding: 6px 14px;
    border-radius: 999px;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    transition: all 0.22s ease;
    white-space: nowrap;
}}
a.nav-pill:hover, a.nav-pill.active {{
    background: rgba(255, 255, 255, 0.88);
    color: #1E293B !important;
    box-shadow: 0 2px 8px rgba(30, 41, 59, 0.08);
}}
.status-pill-badge {{
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(255, 255, 255, 0.82);
    color: #1E293B;
    border: 1.5px solid rgba(255, 255, 255, 0.92);
    font-family: 'Quicksand', sans-serif;
    font-size: 0.84rem;
    font-weight: 700;
    padding: 6px 14px;
    border-radius: 999px;
    box-shadow: 0 2px 8px rgba(30, 41, 59, 0.06);
    white-space: nowrap;
}}

/* 2. HERO BANNER FROSTED WATERCOLOR + MOTION WARNA */
.hero-glass-banner {{
    background: linear-gradient(120deg, rgba(217, 237, 232, 0.74), rgba(224, 242, 254, 0.72), rgba(254, 243, 199, 0.76), rgba(220, 252, 231, 0.74));
    background-size: 300% 300%;
    animation: pastelColorMorph 14s ease-in-out infinite;
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1.5px solid rgba(255, 255, 255, 0.85);
    border-radius: 24px;
    padding: 26px 32px;
    margin-bottom: 18px;
    display: grid;
    grid-template-columns: 1.6fr 1fr;
    align-items: center;
    gap: 24px;
}}
.hero-chip {{
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(255, 255, 255, 0.82);
    color: #334155;
    border: 1px solid rgba(255, 255, 255, 0.95);
    padding: 5px 14px;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.02em;
    margin-bottom: 12px;
}}
.hero-glass-banner h1 {{
    color: #1E293B !important;
    font-size: 2.22rem;
    font-weight: 800;
    margin: 0 0 10px 0;
    line-height: 1.15;
}}
.hero-glass-banner p {{
    color: #1E293B;
    font-size: 0.98rem;
    margin: 0;
    line-height: 1.6;
    font-weight: 600;
    max-width: 620px;
}}
.hero-book-frame {{
    display: flex;
    justify-content: flex-end;
    align-items: center;
}}
.hero-book-card {{
    background: rgba(255, 255, 255, 0.86);
    border: 2px solid rgba(255, 255, 255, 0.96);
    border-radius: 18px;
    padding: 6px;
    box-shadow: 0 10px 24px rgba(30, 41, 59, 0.12);
    animation: bookHoverBob 4.5s ease-in-out infinite;
    width: 100%;
    max-width: 285px;
}}
.hero-book-card img {{
    width: 100%;
    height: 175px;
    object-fit: cover;
    border-radius: 14px;
    display: block;
}}
@media (max-width: 900px) {{
    .hero-glass-banner {{ grid-template-columns: 1fr; }}
    .hero-book-frame {{ justify-content: center; }}
}}

/* 3. EXPANDER METODOLOGI + MOTION WARNA */
div[data-testid="stExpander"] {{
    background: linear-gradient(125deg, rgba(254, 249, 231, 0.76), rgba(226, 246, 236, 0.74), rgba(224, 242, 254, 0.76)) !important;
    background-size: 280% 280% !important;
    animation: pastelColorMorph 13s ease-in-out infinite !important;
    backdrop-filter: blur(12px) !important;
    -webkit-backdrop-filter: blur(12px) !important;
    border: 1.5px solid rgba(255, 255, 255, 0.85) !important;
    border-radius: 16px !important;
    margin-bottom: 18px !important;
    overflow: hidden;
}}
div[data-testid="stExpander"] details summary {{
    background: transparent !important;
    font-family: 'Quicksand', sans-serif !important;
    font-size: 0.95rem !important;
    font-weight: 700 !important;
    color: #1E293B !important;
    padding: 6px 12px !important;
}}

/* 4. SEMUA KOTAK CONTAINER (FILTER, GRAFIK, TABEL) = TRANSPARAN + MOTION WARNA BERUBAH-UBAH */
div[data-testid="stVerticalBlockBorderWrapper"],
div[data-testid="stVerticalBlock"][data-border="true"],
div[data-border="true"] {{
    background: linear-gradient(130deg, rgba(254, 249, 231, 0.74), rgba(220, 252, 231, 0.72), rgba(224, 242, 254, 0.74), rgba(252, 231, 243, 0.72)) !important;
    background-size: 320% 320% !important;
    animation: pastelColorMorph 11s ease-in-out infinite !important;
    backdrop-filter: blur(13px) !important;
    -webkit-backdrop-filter: blur(13px) !important;
    border: 1.5px solid rgba(255, 255, 255, 0.84) !important;
    border-radius: 22px !important;
    padding: 18px 22px !important;
}}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {{
    background-color: rgba(255, 255, 255, 0.86) !important;
    border-radius: 12px !important;
    border: 1px solid rgba(255, 255, 255, 0.95) !important;
}}

div.stButton > button {{
    background: rgba(255, 255, 255, 0.86) !important;
    color: #1E293B !important;
    border: 1.5px solid rgba(255, 255, 255, 0.95) !important;
    border-radius: 999px !important;
    font-family: 'Quicksand', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.84rem !important;
    box-shadow: 0 2px 6px rgba(30, 41, 59, 0.05) !important;
    transition: all 0.2s ease !important;
}}
div.stButton > button:hover {{
    background: rgba(226, 236, 224, 0.96) !important;
    transform: translateY(-1px);
}}

.section-anchor {{
    display: block;
    position: relative;
    top: -105px;
    visibility: hidden;
}}
.box-header-title {{
    font-size: 1.32rem;
    font-weight: 800;
    color: #1E293B;
    margin: 0 0 8px 0;
    display: flex;
    align-items: center;
    gap: 8px;
}}
.floating-sec-pill {{
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: linear-gradient(125deg, rgba(254, 249, 231, 0.80), rgba(226, 246, 236, 0.78), rgba(224, 242, 254, 0.80));
    background-size: 280% 280%;
    animation: pastelColorMorph 10s ease-in-out infinite;
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1.5px solid rgba(255, 255, 255, 0.85);
    border-radius: 16px;
    padding: 6px 16px;
    font-family: 'Baloo 2', cursive, sans-serif;
    font-size: 1.28rem;
    font-weight: 800;
    color: #1E293B;
    margin: 0.3rem 0 0.85rem 0;
}}

/* 5. KARTU KPI PASTEL + MOTION WARNA BERUBAH-UBAH */
.kpi-botanical-card {{
    position: relative;
    overflow: hidden;
    border-radius: 18px;
    padding: 18px 20px;
    border: 1.5px solid rgba(255, 255, 255, 0.86);
    box-shadow: 0 8px 20px rgba(30, 41, 59, 0.08);
    backdrop-filter: blur(11px);
    -webkit-backdrop-filter: blur(11px);
    background-size: 260% 260% !important;
    animation: kpiPastelShift 8s ease-in-out infinite;
    transition: transform 0.25s ease, box-shadow 0.25s ease;
    min-height: 118px;
}}
.kpi-botanical-card:hover {{
    transform: translateY(-4px) scale(1.01);
    box-shadow: 0 12px 26px rgba(30, 41, 59, 0.13);
}}
.kpi-botanical-card svg.botanical-art {{
    position: absolute;
    right: -4px;
    bottom: -4px;
    width: 96px;
    height: 96px;
    pointer-events: none;
    opacity: 0.70;
}}
.kpi-lbl {{
    position: relative;
    z-index: 2;
    font-size: 0.86rem;
    font-weight: 700;
    color: #334155;
    margin-bottom: 4px;
}}
.kpi-val {{
    position: relative;
    z-index: 2;
    font-size: 1.75rem;
    font-weight: 800;
    color: #1E293B;
    line-height: 1.15;
    margin-bottom: 4px;
}}
.kpi-sub {{
    position: relative;
    z-index: 2;
    font-size: 0.76rem;
    font-weight: 700;
    color: #475569;
}}

/* 6. KARTU INSIGHT & TEMUAN + MOTION WARNA */
.chart-note {{
    background: rgba(255, 255, 255, 0.76);
    border: 1px solid rgba(255, 255, 255, 0.92);
    border-radius: 12px;
    padding: 8px 13px;
    font-size: 0.85rem;
    font-weight: 600;
    color: #1E293B;
    margin-top: 4px;
}}
.fun-card {{
    border: 1.5px solid rgba(255, 255, 255, 0.86);
    border-radius: 18px;
    padding: 15px 19px;
    margin-bottom: 12px;
    box-shadow: 0 6px 16px rgba(30, 41, 59, 0.06);
    backdrop-filter: blur(11px);
    -webkit-backdrop-filter: blur(11px);
    background-size: 260% 260% !important;
    animation: kpiPastelShift 9s ease-in-out infinite;
}}
.fun-card:last-child {{
    margin-bottom: 0;
}}
.fun-card-title {{
    font-weight: 800;
    font-size: 1.08rem;
    color: #1E293B;
    margin-bottom: 4px;
}}
.fun-card-desc {{
    font-size: 0.91rem;
    color: #1E293B;
    margin: 0;
    line-height: 1.52;
    font-weight: 600;
}}

.temuan-photo-card {{
    background: linear-gradient(135deg, rgba(255, 255, 255, 0.82), rgba(224, 242, 254, 0.78), rgba(254, 249, 231, 0.82));
    background-size: 260% 260%;
    animation: pastelColorMorph 10s ease-in-out infinite;
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1.5px solid rgba(255, 255, 255, 0.88);
    border-radius: 18px;
    padding: 10px;
    margin-bottom: 12px;
}}
.temuan-photo-card:last-child {{
    margin-bottom: 0;
}}
.temuan-photo-card img {{
    width: 100%;
    height: 152px;
    object-fit: cover;
    border-radius: 13px;
    display: block;
}}
.temuan-photo-cap {{
    font-size: 0.8rem;
    font-weight: 700;
    color: #334155;
    text-align: center;
    margin-top: 7px;
}}

/* TABS + MOTION WARNA */
.stTabs [data-baseweb="tab-list"] {{
    background: linear-gradient(125deg, rgba(254, 249, 231, 0.80), rgba(226, 246, 236, 0.78), rgba(224, 242, 254, 0.80));
    background-size: 280% 280%;
    animation: pastelColorMorph 10s ease-in-out infinite;
    backdrop-filter: blur(12px);
    padding: 5px;
    border-radius: 16px;
    border: 1.5px solid rgba(255, 255, 255, 0.85);
    gap: 6px;
    width: fit-content;
}}
.stTabs [data-baseweb="tab"] {{
    border-radius: 12px;
    padding: 7px 18px;
    font-family: 'Quicksand', sans-serif;
    font-size: 0.92rem;
    font-weight: 700;
    color: #334155;
}}
.stTabs [aria-selected="true"] {{
    background-color: rgba(255, 255, 255, 0.92) !important;
    color: #1E293B !important;
    border: 1px solid rgba(255, 255, 255, 0.95);
}}

div[data-testid="stDataFrame"] {{
    background: rgba(255, 255, 255, 0.85) !important;
    border: 1.5px solid rgba(255, 255, 255, 0.92) !important;
    border-radius: 16px !important;
    padding: 6px !important;
}}

/* 7. KARTU TIM PENCIPTA + MOTION WARNA + AVATAR GHIBLI */
.team-glass-box {{
    margin-top: 1.6rem;
    background: linear-gradient(130deg, rgba(254, 249, 231, 0.76), rgba(220, 252, 231, 0.74), rgba(224, 242, 254, 0.76), rgba(252, 231, 243, 0.74));
    background-size: 320% 320%;
    animation: pastelColorMorph 12s ease-in-out infinite;
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border: 1.5px solid rgba(255, 255, 255, 0.85);
    border-radius: 22px;
    padding: 20px 26px;
    scroll-margin-top: 105px;
}}
.team-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 14px;
    margin-top: 10px;
    margin-bottom: 12px;
}}
@media (max-width: 850px) {{
    .team-grid {{ grid-template-columns: 1fr; }}
}}
.member-pill-card {{
    background: linear-gradient(135deg, rgba(255, 255, 255, 0.84), rgba(240, 253, 244, 0.82), rgba(240, 249, 255, 0.84));
    background-size: 240% 240%;
    animation: kpiPastelShift 9s ease-in-out infinite;
    backdrop-filter: blur(8px);
    border: 1.5px solid rgba(255, 255, 255, 0.92);
    border-radius: 18px;
    padding: 12px 16px;
    display: flex;
    align-items: center;
    gap: 14px;
    box-shadow: 0 4px 12px rgba(30, 41, 59, 0.05);
    transition: transform 0.22s ease;
}}
.member-pill-card:hover {{
    transform: translateY(-3px);
}}
.member-ghibli-avatar {{
    width: 52px;
    height: 52px;
    border-radius: 50%;
    border: 2px solid #FFFFFF;
    box-shadow: 0 3px 10px rgba(30, 41, 59, 0.12);
    object-fit: cover;
    flex-shrink: 0;
}}
.member-name {{
    font-size: 1.04rem;
    font-weight: 800;
    color: #1E293B;
    margin: 0;
    line-height: 1.15;
}}
.member-nim {{
    font-size: 0.8rem;
    font-weight: 700;
    color: #475569;
    margin: 2px 0 0 0;
}}
</style>""",
    unsafe_allow_html=True,
)


# Memuat & menyesuaikan skala harga buku ke rentang pasar buku di Indonesia (20.000 - 120.000)
@st.cache_data
def muat_data():
  data = pd.read_csv("data/clean_data.csv")
  data["harga_buku"] = (data["harga_gbp"] * 2000).round(-2).astype(int)
  return data


try:
  df = muat_data()
except FileNotFoundError:
  st.error(
      "Berkas 'data/clean_data.csv' tidak ditemukan. Pastikan dataset bersih"
      " sudah tersimpan di dalam folder data/."
  )
  st.stop()

# Slot navbar paling atas agar tetap sticky di puncak dan lencananya dinamis
navbar_slot = st.empty()

# ==========================================
# 2. HERO BANNER FROSTED WATERCOLOR
# ==========================================
st.markdown(
    """<div class="hero-glass-banner">
<div>
<div class="hero-chip">🎈 EKSPLORASI DATA SERU & INTERAKTIF</div>
<h1>Petualangan Data Katalog dan Harga Buku!</h1>
<p>Yuk jelajahi ribuan koleksi buku seru dari 50 kategori! Lihat bagaimana harga, kategori, dan bintang penilaian saling bermain dalam visualisasi warna-warni.</p>
</div>
<div class="hero-book-frame">
<div class="hero-book-card">
<img src="https://images.unsplash.com/photo-1512820790803-83ca734da794?auto=format&fit=crop&w=700&q=85" alt="Tumpukan Buku Klasik" loading="lazy" />
</div>
</div>
</div>""",
    unsafe_allow_html=True,
)

# ==========================================
# 3. EXPANDER METODOLOGI FROSTED GLASS
# ==========================================
with st.expander(
    "📖 Cerita di Balik Data & Cara Pengumpulannya", expanded=False
):
  col_info1, col_info2 = st.columns([2.4, 1])
  with col_info1:
    st.markdown(f"""
- **Sumber Petualangan Data:** [Katalog Books to Scrape](https://books.toscrape.com/)
- **Cara Pengumpulan:** Otomatisasi *Web Scraping* Python (`requests` & `BeautifulSoup4`) dengan jeda 1 detik antarhalaman.
- **Tanggal Pengambilan:** 8 Desember 2026
- **Penyesuaian Skala Harga:** Nilai harga mentah hasil *scraping* dinormalisasi dengan faktor pengali 2.000 agar merepresentasikan kisaran harga buku umum di Indonesia (`20.000` hingga `120.000`) tanpa mengubah distribusi statistik maupun korelasinya.
- **Isi Kotak Data Bersih:** **{format_angka(len(df))} buku** dengan **{len(df.columns)} informasi utama** (`judul`, `kategori`, `harga_buku`, `rating`, `stok_status`).
""")
  with col_info2:
    st.image(
        "https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?auto=format&fit=crop&w=600&q=80",
        caption="Rak Penuh Pengetahuan",
        width="stretch",
    )

# ==========================================
# 4. KOTAK FILTER AJAIB EKSPLORASI BUKU
# ==========================================
st.markdown(
    '<span id="sec-filter" class="section-anchor"></span>',
    unsafe_allow_html=True,
)

if "reset_counter" not in st.session_state:
  st.session_state.reset_counter = 0

rc = st.session_state.reset_counter

with st.container(border=True):
  top_f1, top_f2 = st.columns([4.2, 1])
  with top_f1:
    st.markdown(
        '<div class="box-header-title">🎨 Kotak Filter Ajaib Eksplorasi'
        " Buku</div>",
        unsafe_allow_html=True,
    )
  with top_f2:
    if st.button("🔄 Atur Ulang Filter", width="stretch"):
      st.session_state.reset_counter += 1
      st.rerun()

  f_col1, f_col2, f_col3, f_col4 = st.columns([1.8, 1.4, 1.8, 1.8])

  with f_col1:
    semua_kategori = sorted(df["kategori"].dropna().unique().tolist())
    pilih_kategori = st.multiselect(
        "Kategori Buku",
        options=semua_kategori,
        default=[],
        placeholder="Pilih kategori (50)",
        key=f"kat_{rc}",
    )

  with f_col2:
    semua_rating = sorted(df["rating"].dropna().unique().tolist())
    pilih_rating = st.multiselect(
        "Rating Bintang",
        options=semua_rating,
        default=[],
        placeholder="Pilih bintang (1–5)",
        key=f"rat_{rc}",
    )

  with f_col3:
    harga_maks = int(df["harga_buku"].max())
    pilih_harga = st.slider(
        "Rentang Harga",
        min_value=0,
        max_value=harga_maks,
        value=(0, harga_maks),
        step=5000,
        key=f"hrg_{rc}",
    )
    st.caption(
        f"Aktif: **{format_angka(pilih_harga[0])}** –"
        f" **{format_angka(pilih_harga[1])}**"
    )

  with f_col4:
    kata_kunci = st.text_input(
        "Cari Judul",
        placeholder="Ketik judul buku...",
        key=f"src_{rc}",
    )

# Terapkan filter
df_terfilter = df.copy()
if pilih_kategori:
  df_terfilter = df_terfilter[df_terfilter["kategori"].isin(pilih_kategori)]

df_terfilter = df_terfilter[
    (df_terfilter["harga_buku"] >= pilih_harga[0])
    & (df_terfilter["harga_buku"] <= pilih_harga[1])
]

if pilih_rating:
  df_terfilter = df_terfilter[df_terfilter["rating"].isin(pilih_rating)]

if kata_kunci:
  df_terfilter = df_terfilter[
      df_terfilter["judul"].str.contains(kata_kunci, case=False, na=False)
  ]

# Render Navbar Dinamis di slot paling atas
jumlah_aktif = format_angka(len(df_terfilter))
navbar_slot.markdown(
    f"""<div class="ghibli-glass-navbar" id="top-nav-bar">
<div class="brand-group">
<div class="brand-icon-box">📚</div>
<div>
<p class="brand-name">PustakaCeria</p>
<p class="brand-inst">Teknologi Informasi • UIN Ar-Raniry</p>
</div>
</div>
<div class="nav-links-row">
<a href="#sec-filter" data-target="sec-filter" class="nav-pill active">🎨 Filter</a>
<a href="#sec-kpi" data-target="sec-kpi" class="nav-pill">🌟 Ringkasan</a>
<a href="#sec-grafik" data-target="sec-grafik" class="nav-pill">📊 Grafik</a>
<a href="#sec-temuan" data-target="sec-temuan" class="nav-pill">💡 Temuan</a>
<a href="#sec-tim" data-target="sec-tim" class="nav-pill">👥 Tim Kami</a>
</div>
<div class="status-pill-badge">
<span>✨ {jumlah_aktif} Buku Aktif!</span>
</div>
</div>""",
    unsafe_allow_html=True,
)

if df_terfilter.empty:
  st.warning(
      "Tidak ada buku yang cocok dengan filter ini. Klik tombol **Atur Ulang"
      " Filter** di kanan atas untuk mengembalikan seluruh koleksi."
  )
  st.stop()

st.write("")

# ==========================================
# 5. EMPAT KARTU KPI PASTEL + MOTION WARNA BERUBAH-UBAH
# ==========================================
st.markdown(
    '<span id="sec-kpi" class="section-anchor"></span>', unsafe_allow_html=True
)

selisih_buku = len(df_terfilter) - len(df)
tanda_buku = "+" if selisih_buku > 0 else ""

rata_harga = df_terfilter["harga_buku"].mean()
rata_semua = df["harga_buku"].mean()
selisih_rata = rata_harga - rata_semua
tanda_rata = "+" if selisih_rata >= 0 else "-"

median_harga = df_terfilter["harga_buku"].median()
rata_rating = df_terfilter["rating"].mean()

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
  st.markdown(
      f"""<div class="kpi-botanical-card" style="background: linear-gradient(135deg, rgba(255, 242, 178, 0.84), rgba(254, 215, 170, 0.84), rgba(254, 249, 195, 0.86));">
<div class="kpi-lbl">Total Buku</div>
<div class="kpi-val">{format_angka(len(df_terfilter))} buku</div>
<div class="kpi-sub">{tanda_buku}{format_angka(selisih_buku)} dari semua katalog</div>
<svg class="botanical-art" viewBox="0 0 100 100" fill="none">
<circle cx="72" cy="70" r="14" fill="#FDE047"/>
<circle cx="58" cy="64" r="9" fill="#FACC15"/>
<circle cx="82" cy="56" r="10" fill="#FEF08A"/>
<path d="M55 88 Q68 72 86 82" stroke="#CA8A04" stroke-width="2.5" stroke-linecap="round"/>
</svg>
</div>""",
      unsafe_allow_html=True,
  )

with kpi2:
  st.markdown(
      f"""<div class="kpi-botanical-card" style="background: linear-gradient(135deg, rgba(216, 243, 216, 0.84), rgba(167, 243, 208, 0.82), rgba(224, 242, 254, 0.84)); animation-delay: 1.5s;">
<div class="kpi-lbl">Rata-Rata Harga</div>
<div class="kpi-val">{format_angka(rata_harga)}</div>
<div class="kpi-sub">{tanda_rata}{format_angka(abs(selisih_rata))} vs rata-rata total</div>
<svg class="botanical-art" viewBox="0 0 100 100" fill="none">
<path d="M48 88 C52 66, 70 56, 86 58 C82 76, 68 88, 48 88 Z" fill="#86EFAC"/>
<path d="M64 84 C68 68, 80 62, 92 64" stroke="#22C55E" stroke-width="2.5" stroke-linecap="round"/>
<circle cx="76" cy="48" r="8" fill="#BBF7D0"/>
</svg>
</div>""",
      unsafe_allow_html=True,
  )

with kpi3:
  st.markdown(
      f"""<div class="kpi-botanical-card" style="background: linear-gradient(135deg, rgba(212, 238, 247, 0.84), rgba(199, 210, 254, 0.82), rgba(204, 251, 241, 0.84)); animation-delay: 3s;">
<div class="kpi-lbl">Median</div>
<div class="kpi-val">{format_angka(median_harga)}</div>
<div class="kpi-sub">Nilai tengah sebaran harga</div>
<svg class="botanical-art" viewBox="0 0 100 100" fill="none">
<circle cx="74" cy="68" r="7" fill="#7DD3FC"/>
<circle cx="64" cy="62" r="7" fill="#BAE6FD"/>
<circle cx="84" cy="62" r="7" fill="#BAE6FD"/>
<circle cx="68" cy="76" r="7" fill="#BAE6FD"/>
<circle cx="80" cy="76" r="7" fill="#BAE6FD"/>
<circle cx="74" cy="68" r="4" fill="#38BDF8"/>
</svg>
</div>""",
      unsafe_allow_html=True,
  )

with kpi4:
  st.markdown(
      f"""<div class="kpi-botanical-card" style="background: linear-gradient(135deg, rgba(250, 218, 221, 0.84), rgba(245, 208, 254, 0.82), rgba(254, 243, 199, 0.84)); animation-delay: 4.5s;">
<div class="kpi-lbl">Rata-Rata Bintang</div>
<div class="kpi-val">{rata_rating:.2f} / 5,0</div>
<div class="kpi-sub">Skala penilaian 1–5 bintang</div>
<svg class="botanical-art" viewBox="0 0 100 100" fill="none">
<path d="M72 46 L76 58 L89 59 L79 67 L82 80 L72 72 L62 80 L65 67 L55 59 L68 58 Z" fill="#FDE047" stroke="#F59E0B" stroke-width="1.5"/>
<circle cx="52" cy="76" r="6" fill="#F9A8D4"/>
<circle cx="86" cy="44" r="5" fill="#FBCFE8"/>
</svg>
</div>""",
      unsafe_allow_html=True,
  )

st.write("")

# ==========================================
# 6. VISUALISASI INTERAKTIF DALAM BINGKAI FROSTED GLASS + MOTION WARNA
# ==========================================
st.markdown(
    '<span id="sec-grafik" class="section-anchor"></span><div'
    ' class="floating-sec-pill">📊 Grafik Eksplorasi Data Buku</div>',
    unsafe_allow_html=True,
)

GAYA_GRAFIK = dict(
    plot_bgcolor="rgba(255, 255, 255, 0.56)",
    paper_bgcolor="rgba(0, 0, 0, 0)",
    font=dict(family="Quicksand, sans-serif", color="#1E293B"),
    title_font=dict(
        family="Baloo 2, cursive, sans-serif", size=16, color="#1E293B"
    ),
    separators=",.",
    margin=dict(t=52, b=22, l=16, r=16),
)

baris1_kiri, baris1_kanan = st.columns(2)

with baris1_kiri:
  with st.container(border=True):
    rata_kategori = (
        df_terfilter.groupby("kategori", as_index=False)["harga_buku"]
        .mean()
        .sort_values(by="harga_buku", ascending=False)
        .head(10)
    )
    grafik_batang = px.bar(
        rata_kategori,
        x="harga_buku",
        y="kategori",
        orientation="h",
        title="🏆 1. Sepuluh Kategori dengan Rata-Rata Harga Tertinggi",
        labels={
            "harga_buku": "Rata-Rata Harga",
            "kategori": "Kategori Buku",
        },
        color="harga_buku",
        color_continuous_scale=["#FDE68A", "#FDBA74", "#F87171"],
    )
    grafik_batang.update_layout(**GAYA_GRAFIK)
    grafik_batang.update_xaxes(
        tickformat=",.0f", gridcolor="rgba(148,163,184,0.22)"
    )
    grafik_batang.update_layout(
        yaxis={"categoryorder": "total ascending"}, coloraxis_showscale=False
    )
    st.plotly_chart(grafik_batang, width="stretch")

    kat_puncak = rata_kategori.iloc[0]["kategori"]
    nilai_puncak = format_angka(rata_kategori.iloc[0]["harga_buku"])
    st.markdown(
        f'<div class="chart-note">💡 <b>Sorotan:</b> Kategori'
        f" <i>{kat_puncak}</i> memimpin dengan rata-rata harga tertinggi"
        f" sebesar <b>{nilai_puncak}</b>.</div>",
        unsafe_allow_html=True,
    )

with baris1_kanan:
  with st.container(border=True):
    grafik_hist = px.histogram(
        df_terfilter,
        x="harga_buku",
        nbins=25,
        marginal="box",
        title="🌈 2. Sebaran Harga Buku & Deteksi Nilai Ekstrem",
        labels={"harga_buku": "Nilai Harga Buku", "count": "Jumlah Buku"},
        color_discrete_sequence=["#6EE7B7"],
    )
    grafik_hist.update_layout(**GAYA_GRAFIK)
    grafik_hist.update_xaxes(
        tickformat=",.0f", gridcolor="rgba(148,163,184,0.22)"
    )
    grafik_hist.update_yaxes(gridcolor="rgba(148,163,184,0.22)")
    grafik_hist.update_traces(marker_line_width=1, marker_line_color="#334155")
    st.plotly_chart(grafik_hist, width="stretch")

    h_min = format_angka(df_terfilter["harga_buku"].min())
    h_max = format_angka(df_terfilter["harga_buku"].max())
    st.markdown(
        f'<div class="chart-note">💡 <b>Sorotan:</b> Harga tersebar merata'
        f" antara <b>{h_min}</b> hingga <b>{h_max}</b> tanpa lonjakan nilai"
        " ekstrem yang menyimpang.</div>",
        unsafe_allow_html=True,
    )

st.write("")
baris2_kiri, baris2_kanan = st.columns(2)

with baris2_kiri:
  with st.container(border=True):
    df_terfilter["label_rating"] = (
        df_terfilter["rating"].astype(str) + " Bintang"
    )
    PALET_PASTEL = ["#FCA5A5", "#FCD34D", "#86EFAC", "#7DD3FC", "#C4B5FD"]
    grafik_box = px.box(
        df_terfilter.sort_values("rating"),
        x="label_rating",
        y="harga_buku",
        color="label_rating",
        title="⭐ 3. Perbandingan Harga di Setiap Tingkat Bintang",
        labels={
            "label_rating": "Tingkat Rating",
            "harga_buku": "Nilai Harga Buku",
        },
        color_discrete_sequence=PALET_PASTEL,
        points="outliers",
    )
    grafik_box.update_layout(**GAYA_GRAFIK)
    grafik_box.update_yaxes(
        tickformat=",.0f", gridcolor="rgba(148,163,184,0.22)"
    )
    grafik_box.update_layout(showlegend=False)
    st.plotly_chart(grafik_box, width="stretch")

    korelasi = df_terfilter["harga_buku"].corr(df_terfilter["rating"])
    nilai_korelasi = (
        f"{korelasi:.3f}".replace(".", ",") if pd.notna(korelasi) else "0,000"
    )
    st.markdown(
        '<div class="chart-note">💡 <b>Sorotan:</b> Kotak median tiap'
        f" bintang sejajar (korelasi <b>{nilai_korelasi}</b>), membuktikan harga"
        " tidak ditentukan oleh jumlah bintang.</div>",
        unsafe_allow_html=True,
    )

with baris2_kanan:
  with st.container(border=True):
    top10_kategori = df_terfilter["kategori"].value_counts().head(10).index
    df_top10 = df_terfilter[df_terfilter["kategori"].isin(top10_kategori)]
    tabel_silang = pd.crosstab(df_top10["kategori"], df_top10["rating"])

    grafik_heatmap = px.imshow(
        tabel_silang,
        text_auto=True,
        aspect="auto",
        color_continuous_scale=["#FEF3C7", "#A7F3D0", "#7DD3FC"],
        title="🎨 4. Peta Warna Jumlah Buku (10 Kategori Terbanyak)",
        labels=dict(
            x="Rating Bintang", y="Kategori Buku", color="Jumlah Buku"
        ),
    )
    grafik_heatmap.update_layout(**GAYA_GRAFIK)
    st.plotly_chart(grafik_heatmap, width="stretch")

    kat_terbanyak = top10_kategori[0]
    jml_terbanyak = format_angka(df_terfilter["kategori"].value_counts().iloc[0])
    st.markdown(
        f'<div class="chart-note">💡 <b>Sorotan:</b> Kategori'
        f" <i>{kat_terbanyak}</i> memiliki koleksi terbanyak"
        f" (<b>{jml_terbanyak} buku</b>) dengan sebaran rating merata.</div>",
        unsafe_allow_html=True,
    )

st.write("")

# ==========================================
# 7. TEMUAN SERU & DAFTAR LENGKAP BUKU
# ==========================================
st.markdown(
    '<span id="sec-temuan" class="section-anchor"></span><div'
    ' class="floating-sec-pill">💡 Temuan Seru & Daftar Lengkap Buku</div>',
    unsafe_allow_html=True,
)

tab_temuan, tab_tabel = st.tabs(
    ["💡 Cerita Temuan Utama", "📋 Tabel Koleksi Buku"]
)

with tab_temuan:
  with st.container(border=True):
    col_t1, col_t2 = st.columns([2.1, 1])
    with col_t1:
      st.markdown(
          """<div class="fun-card" style="background: linear-gradient(135deg, rgba(255, 242, 178, 0.86), rgba(254, 215, 170, 0.84), rgba(254, 249, 195, 0.86));">
<div class="fun-card-title">🏆 1. Kategori Buku dengan Harga Paling Tinggi</div>
<p class="fun-card-desc">Kategori seperti <i>Suspense</i>, <i>Novels</i>, dan <i>Politics</i> punya rata-rata harga paling tinggi di atas rata-rata seluruh katalog (70.148).</p>
</div>
<div class="fun-card" style="background: linear-gradient(135deg, rgba(216, 243, 216, 0.86), rgba(167, 243, 208, 0.84), rgba(224, 242, 254, 0.86)); animation-delay: 1.5s;">
<div class="fun-card-title">🌈 2. Sebaran Harga yang Rapi & Merata</div>
<p class="fun-card-desc">Harga buku tersebar seimbang di kisaran 20.000 sampai 120.000 dengan nilai tengah 72.000, dan tidak ada nilai aneh (<i>outlier</i>) yang melompat jauh.</p>
</div>
<div class="fun-card" style="background: linear-gradient(135deg, rgba(212, 238, 247, 0.86), rgba(199, 210, 254, 0.84), rgba(204, 251, 241, 0.86)); animation-delay: 3s;">
<div class="fun-card-title">⭐ 3. Bintang 5 Tidak Selalu Paling Mahal!</div>
<p class="fun-card-desc">Korelasi harga dan rating mendekati nol (0,028). Artinya, buku berbintang 5 bisa dibanderol sama terjangkaunya (mulai 20.000-an) dengan buku berbintang 1.</p>
</div>
<div class="fun-card" style="background: linear-gradient(135deg, rgba(250, 218, 221, 0.86), rgba(245, 208, 254, 0.84), rgba(254, 243, 199, 0.86)); animation-delay: 4.5s;">
<div class="fun-card-title">🧭 4. Catatan Batasan Data</div>
<p class="fun-card-desc">Dataset ini berasal dari katalog simulasi pada satu waktu pengambilan sehingga menggambarkan potret katalog secara deskriptif, bukan data penjualan nyata.</p>
</div>""",
          unsafe_allow_html=True,
      )
    with col_t2:
      st.markdown(
          """<div class="temuan-photo-card">
<img src="https://images.unsplash.com/photo-1519682337058-a94d519337bc?auto=format&fit=crop&w=700&q=85" alt="Membaca Buku" loading="lazy" />
<div class="temuan-photo-cap">📚 Membaca Membuka Jendela Dunia</div>
</div>
<div class="temuan-photo-card" style="animation-delay: 2.5s;">
<img src="https://images.unsplash.com/photo-1507842217343-583bb7270b66?auto=format&fit=crop&w=700&q=85" alt="Perpustakaan Hangat" loading="lazy" />
<div class="temuan-photo-cap">🌿 Eksplorasi 50 Kategori Literatur</div>
</div>""",
          unsafe_allow_html=True,
      )

with tab_tabel:
  with st.container(border=True):
    st.markdown(
        '<div class="box-header-title">📋 Tabel Koleksi Buku Terfilter</div>',
        unsafe_allow_html=True,
    )
    df_tampil = df_terfilter[
        ["judul", "kategori", "harga_buku", "rating", "stok_status"]
    ].rename(
        columns={
            "judul": "Judul Buku",
            "kategori": "Kategori",
            "harga_buku": "Harga Buku",
            "rating": "Rating (1–5)",
            "stok_status": "Status Stok",
        }
    )

    def warnai_baris_tabel(row):
      warna_rating = {
          5: "background-color: #DCFCE7; color: #1E293B;",
          4: "background-color: #E0F2FE; color: #1E293B;",
          3: "background-color: #FEF9C3; color: #1E293B;",
          2: "background-color: #FFEDD5; color: #1E293B;",
          1: "background-color: #FEE2E2; color: #1E293B;",
      }
      gaya = warna_rating.get(
          row["Rating (1–5)"], "background-color: #FFFFFF; color: #1E293B;"
      )
      return [gaya] * len(row)

    df_styled = (
        df_tampil.style.apply(warnai_baris_tabel, axis=1)
        .format({"Harga Buku": format_angka})
        .set_properties(
            **{
                "font-family": "Quicksand, sans-serif",
                "font-weight": "600",
            }
        )
    )
    st.dataframe(df_styled, width="stretch", height=420)

    df_ekspor = df_tampil.copy()
    df_ekspor["Harga Buku"] = df_ekspor["Harga Buku"].apply(format_angka)
    berkas_csv = df_ekspor.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        label="🎁 Unduh Data Terfilter (.CSV)",
        data=berkas_csv,
        file_name="katalog_buku_ceria.csv",
        mime="text/csv",
    )

# ==========================================
# 8. KARTU TIM PENCIPTA PROYEK (AVATAR GHIBLI SESUAI GENDER)
# ==========================================
st.markdown(
    f"""<span id="sec-tim" class="section-anchor"></span><div class="team-glass-box">
<div class="box-header-title">🎨 Tim Pencipta Proyek Data Analitik</div>
<div class="team-grid">
<div class="member-pill-card">
<img src="{uri_av_rizka}" class="member-ghibli-avatar" alt="Rizka Ulfina" />
<div>
<p class="member-name">Rizka Ulfina</p>
<p class="member-nim">NIM: 250705094</p>
</div>
</div>
<div class="member-pill-card" style="animation-delay: 1.5s;">
<img src="{uri_av_alifa}" class="member-ghibli-avatar" alt="T. Alifa Zahira Putri" />
<div>
<p class="member-name">T. Alifa Zahira Putri</p>
<p class="member-nim">NIM: 250705118</p>
</div>
</div>
<div class="member-pill-card" style="animation-delay: 3s;">
<img src="{uri_av_hafiz}" class="member-ghibli-avatar" alt="Muhammad Al Hafiz" />
<div>
<p class="member-name">Muhammad Al Hafiz</p>
<p class="member-nim">NIM: 250705198</p>
</div>
</div>
</div>
<div style="font-size: 0.85rem; color: #334155; font-weight: 700; text-align: center;">
Program Studi Teknologi Informasi • Fakultas Sains dan Teknologi • UIN Ar-Raniry Banda Aceh
</div>
</div>""",
    unsafe_allow_html=True,
)

# ==========================================
# 9. SKRIP FULLSCREEN BACKGROUND + ORNAMEN & MOTION WARNA KOTAK
# ==========================================
st.iframe(
    f"""<script>
(function() {{
    const parentWin = window.parent;
    const parentDoc = parentWin.document;

    const fotoUrl = "{foto_src}";
    const targetsBg = [
        parentDoc.documentElement,
        parentDoc.body,
        parentDoc.querySelector('[data-testid="stAppViewContainer"]'),
        parentDoc.querySelector('.stApp')
    ];
    targetsBg.forEach(node => {{
        if (!node) return;
        node.style.setProperty('background-image', `url("${{fotoUrl}}")`, 'important');
        node.style.setProperty('background-size', 'cover', 'important');
        node.style.setProperty('background-position', 'center bottom', 'important');
        node.style.setProperty('background-repeat', 'no-repeat', 'important');
        node.style.setProperty('background-attachment', 'fixed', 'important');
    }});

    if (!parentDoc.getElementById('ghibli-ambient-layer')) {{
        const ambient = parentDoc.createElement('div');
        ambient.id = 'ghibli-ambient-layer';
        ambient.innerHTML = `
            <img src="{uri_birds}" class="anim-birds-box" alt="" />
            <img src="{uri_bf_orange}" class="anim-bf-1" alt="" />
            <img src="{uri_bf_blue}" class="anim-bf-2" alt="" />
            <div class="floating-petal" style="bottom: 14%; right: 14%; width: 11px; height: 8px; background: #F05D48;"></div>
            <div class="floating-petal" style="bottom: 18%; right: 20%; width: 9px; height: 7px; background: #FA9446; animation-delay: 3.5s;"></div>
            <div class="floating-petal" style="bottom: 22%; right: 10%; width: 8px; height: 8px; background: #FFFDF7; animation-delay: 6.5s;"></div>
        `;
        parentDoc.body.insertBefore(ambient, parentDoc.body.firstChild);
    }}

    function styleAnimatedContainers() {{
        const blockContainer = parentDoc.querySelector('.block-container');
        if (!blockContainer) return;

        const knownSelectors = [
            'div[data-testid="stVerticalBlockBorderWrapper"]',
            'div[data-testid="stVerticalBlock"][data-border="true"]',
            'div[data-border="true"]'
        ];
        parentDoc.querySelectorAll(knownSelectors.join(',')).forEach((el, idx) => {{
            el.style.setProperty('background', 'linear-gradient(130deg, rgba(254, 249, 231, 0.74), rgba(220, 252, 231, 0.72), rgba(224, 242, 254, 0.74), rgba(252, 231, 243, 0.72))', 'important');
            el.style.setProperty('background-size', '320% 320%', 'important');
            el.style.setProperty('animation', `pastelColorMorph 11s ease-in-out ${{idx * 1.2}}s infinite`, 'important');
            el.style.setProperty('backdrop-filter', 'blur(13px)', 'important');
            el.style.setProperty('-webkit-backdrop-filter', 'blur(13px)', 'important');
            el.style.setProperty('border', '1.5px solid rgba(255, 255, 255, 0.84)', 'important');
            el.style.setProperty('border-radius', '22px', 'important');
            el.style.setProperty('padding', '18px 22px', 'important');
        }});

        blockContainer.querySelectorAll('div').forEach((el, idx) => {{
            if (el.dataset.glassStyled) return;
            if (el.closest('[data-baseweb]') || el.closest('[data-testid="stDataFrame"]')) return;
            const cs = parentWin.getComputedStyle(el);
            if (cs.borderStyle === 'solid' && cs.borderWidth === '1px' && el.offsetHeight > 90 && el.offsetWidth > 260) {{
                el.dataset.glassStyled = 'true';
                el.style.setProperty('background', 'linear-gradient(130deg, rgba(254, 249, 231, 0.74), rgba(220, 252, 231, 0.72), rgba(224, 242, 254, 0.74), rgba(252, 231, 243, 0.72))', 'important');
                el.style.setProperty('background-size', '320% 320%', 'important');
                el.style.setProperty('animation', `pastelColorMorph 11s ease-in-out ${{(idx % 5) * 1.1}}s infinite`, 'important');
                el.style.setProperty('backdrop-filter', 'blur(13px)', 'important');
                el.style.setProperty('-webkit-backdrop-filter', 'blur(13px)', 'important');
                el.style.setProperty('border', '1.5px solid rgba(255, 255, 255, 0.84)', 'important');
                el.style.setProperty('border-radius', '22px', 'important');
                el.style.setProperty('padding', '18px 22px', 'important');
            }}
        }});
    }}

    styleAnimatedContainers();
    setTimeout(styleAnimatedContainers, 250);
    setTimeout(styleAnimatedContainers, 800);

    if (!parentWin.__glassObserverV3) {{
        parentWin.__glassObserverV3 = new MutationObserver(() => {{
            styleAnimatedContainers();
        }});
        parentWin.__glassObserverV3.observe(parentDoc.body, {{ childList: true, subtree: true }});
    }}

    function scrollToSection(targetId) {{
        const targetEl = parentDoc.getElementById(targetId);
        if (!targetEl) return;

        parentDoc.querySelectorAll('a.nav-pill').forEach(b => {{
            b.classList.toggle('active', b.getAttribute('data-target') === targetId);
        }});

        targetEl.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
    }}

    if (!parentWin.__navDelegatedGlassV3) {{
        parentWin.__navDelegatedGlassV3 = true;
        parentDoc.addEventListener('click', function(e) {{
            const link = e.target.closest('a.nav-pill[data-target]');
            if (link) {{
                e.preventDefault();
                const targetId = link.getAttribute('data-target');
                parentWin.history.replaceState(null, '', '#' + targetId);
                scrollToSection(targetId);
            }}
        }}, true);
    }}

    function loadScript(src) {{
        return new Promise((resolve, reject) => {{
            if (parentDoc.querySelector(`script[src="${{src}}"]`)) {{
                resolve();
                return;
            }}
            const s = parentDoc.createElement('script');
            s.src = src;
            s.onload = resolve;
            s.onerror = reject;
            parentDoc.head.appendChild(s);
        }});
    }}

    async function initGentleMotion() {{
        try {{
            await loadScript('https://cdn.jsdelivr.net/npm/motion@11.11.13/dist/motion.js');
            const Motion = parentWin.Motion;
            if (Motion && Motion.animate && Motion.stagger) {{
                const {{ animate, stagger }} = Motion;
                const kpis = parentDoc.querySelectorAll('.kpi-botanical-card');
                if (kpis.length > 0) {{
                    animate(
                        kpis,
                        {{ opacity: [0, 1], y: [18, 0] }},
                        {{ type: "spring", stiffness: 280, damping: 22, delay: stagger(0.07) }}
                    );
                }}
            }}
        }} catch (err) {{
            console.warn("Motion fallback:", err);
        }}
    }}

    setTimeout(initGentleMotion, 200);
}})();
</script>""",
    height=1,
)