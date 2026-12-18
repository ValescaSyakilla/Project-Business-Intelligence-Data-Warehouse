"""
Dashboard Interaktif Laporan Program Loyalitas blu (2025)
Jalankan: streamlit run app.py
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

st.set_page_config(
    page_title="bluLoyalty · Laporan Kinerja 2025",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------------------------
# Palet & Tema Visual Mandiri (blu by BCA Digital · Selalu Mode Terang)
# ---------------------------------------------------------------------------
BLU_NAVY = "#0B2545"
BLU_BLUE = "#005BCA"
BLU_SKY = "#00A3E0"
BLU_MID = "#007ED6"
BLU_LIGHT = "#7CBBE8"
BLU_SOFT_BAR = "#A6D8F5"
BLU_TURQ = "#00BFD6"
BLU_SLATE = "#5E83A8"
BLU_TEXT = "#4A6785"
BLU_MUTED = "#5F7B99"
BLU_BORDER = "#D9E6F2"
BLU_CANVAS = "#F2F7FC"
BLU_RED = "#DC2626"

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
  color-scheme: light !important;
  --blu-navy: #0B2545;
  --blu-blue: #005BCA;
  --blu-turq: #00BFD6;
  --blu-canvas: #F2F7FC;
  --blu-border: #D9E6F2;
  --blu-muted: #5F7B99;
  --blu-text: #4A6785;
}

html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"] {
  background-color: #F2F7FC !important;
  color: #0B2545 !important;
  font-family: 'Inter', 'Segoe UI', Roboto, -apple-system, sans-serif !important;
}

[data-testid="stHeader"],
header[data-testid="stHeader"],
.stAppHeader {
  display: none !important;
  height: 0 !important;
  min-height: 0 !important;
  visibility: hidden !important;
}

[data-testid="stToolbar"], [data-testid="stDecoration"], #MainMenu, footer {
  display: none !important;
  visibility: hidden !important;
  height: 0 !important;
}

[data-testid="stSidebar"], [data-testid="collapsedControl"] {
  display: none !important;
}

.block-container,
[data-testid="stMainBlockContainer"],
[data-testid="stAppViewBlockContainer"] {
  max-width: 1280px !important;
  margin-left: auto !important;
  margin-right: auto !important;
  padding-top: 1.5rem !important;
  padding-bottom: 2.5rem !important;
  padding-left: 1.5rem !important;
  padding-right: 1.5rem !important;
}

/* Memaksa teks & form tetap rapi meski browser dalam mode gelap (tanpa menimpa font ikon Material) */
[data-testid="stMarkdownContainer"],
[data-testid="stWidgetLabel"] p,
[data-testid="stTab"] p,
[data-baseweb="select"] {
  font-family: 'Inter', 'Segoe UI', Roboto, -apple-system, sans-serif;
}

[data-testid="stWidgetLabel"] p {
  color: #4A6785 !important;
  font-size: 0.75rem !important;
  font-weight: 600 !important;
  margin-bottom: 0.2rem !important;
}

[data-baseweb="select"] > div {
  background-color: #FFFFFF !important;
  border: 1px solid #C2D6E9 !important;
  border-radius: 10px !important;
  color: #0B2545 !important;
  min-height: 38px !important;
  box-shadow: none !important;
}

[data-baseweb="select"] > div:hover {
  border-color: #005BCA !important;
}

[data-baseweb="select"] span,
[data-baseweb="select"] input,
[data-baseweb="select"] svg {
  color: #0B2545 !important;
  fill: #4A6785 !important;
}

[data-baseweb="popover"] ul,
[data-baseweb="menu"] {
  background-color: #FFFFFF !important;
  border: 1px solid #D9E6F2 !important;
  border-radius: 10px !important;
  color: #0B2545 !important;
}

[data-baseweb="popover"] li,
[role="option"] {
  background-color: #FFFFFF !important;
  color: #0B2545 !important;
}

[role="option"]:hover,
[role="option"][aria-selected="true"] {
  background-color: #EBF3FA !important;
  color: #005BCA !important;
  font-weight: 600 !important;
}

/* Radio pill toggle */
[data-testid="stRadio"] > div[role="radiogroup"] {
  display: inline-flex !important;
  gap: 0.25rem !important;
  background-color: #EBF3FA !important;
  padding: 0.25rem !important;
  border-radius: 10px !important;
}

[data-testid="stRadio"] label {
  background: transparent !important;
  border-radius: 8px !important;
  padding: 0.3rem 0.75rem !important;
  margin: 0 !important;
  cursor: pointer !important;
}

[data-testid="stRadio"] label p {
  color: #0B2545 !important;
  font-size: 0.78rem !important;
  font-weight: 600 !important;
}

/* Tab navigasi utama & sub-tab (tanpa garis merah bawaan Streamlit) */
.stTabs [data-baseweb="tab-list"],
[data-testid="stTabs"] [data-baseweb="tab-list"] {
  gap: 0.3rem !important;
  background-color: #FFFFFF !important;
  padding: 0.35rem 0.5rem 0 !important;
  border-radius: 12px !important;
  border: 1px solid #D9E6F2 !important;
  box-shadow: 0 1px 2px rgba(11, 37, 69, 0.04) !important;
  margin-bottom: 1.25rem !important;
  overflow-x: auto !important;
  overflow-y: hidden !important;
  flex-wrap: nowrap !important;
  scrollbar-width: none !important;
}

.stTabs [data-baseweb="tab-list"]::-webkit-scrollbar {
  display: none !important;
}

.stTabs [data-baseweb="tab"],
button[data-baseweb="tab"],
[data-testid="stTabs"] [role="tab"] {
  height: auto !important;
  padding: 0.55rem 1rem !important;
  border-radius: 8px 8px 0 0 !important;
  background-color: transparent !important;
  color: #4A6785 !important;
  font-weight: 600 !important;
  font-size: 0.85rem !important;
  border: none !important;
  white-space: nowrap !important;
  flex-shrink: 0 !important;
}

.stTabs [data-baseweb="tab"] p,
[data-testid="stTabs"] [role="tab"] p {
  color: inherit !important;
  font-size: 0.85rem !important;
  font-weight: 600 !important;
  margin: 0 !important;
}

.stTabs [data-baseweb="tab"]:hover,
[data-testid="stTabs"] [role="tab"]:hover {
  background-color: #F2F7FC !important;
  color: #0B2545 !important;
}

.stTabs [aria-selected="true"],
[data-testid="stTabs"] [role="tab"][aria-selected="true"],
button[data-baseweb="tab"][aria-selected="true"] {
  background-color: #E6F2FC !important;
  color: #005BCA !important;
  border-bottom-color: #005BCA !important;
}

div[data-baseweb="tab-highlight"],
.stTabs [data-baseweb="tab-highlight"],
[data-testid="stTabs"] [data-baseweb="tab-highlight"],
[data-baseweb="tab-highlight"] {
  background-color: #005BCA !important;
  height: 3px !important;
  border-radius: 999px !important;
}

div[data-baseweb="tab-border"],
.stTabs [data-baseweb="tab-border"],
[data-testid="stTabs"] [data-baseweb="tab-border"],
[data-baseweb="tab-border"] {
  background-color: transparent !important;
  height: 0 !important;
}

/* Kontainer border Streamlit agar tampil seperti kartu putih bersih */
[data-testid="stVerticalBlockBorderWrapper"] {
  background-color: #FFFFFF !important;
  border: 1px solid #D9E6F2 !important;
  border-radius: 14px !important;
  padding: 1.1rem 1.25rem !important;
  box-shadow: 0 1px 3px rgba(11, 37, 69, 0.04) !important;
}

/* Brand Header (sinkron di desktop & mobile) */
.blu-topbar {
  background-color: #FFFFFF;
  border: 1px solid #D9E6F2;
  border-radius: 14px;
  padding: 0.95rem 1.35rem;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 0.6rem 1rem;
  margin-bottom: 0.75rem;
  box-shadow: 0 1px 3px rgba(11, 37, 69, 0.04);
}
.blu-brand-group {
  display: flex;
  flex-direction: column;
  min-width: 0;
}
.blu-wordmark {
  font-size: clamp(1.25rem, 2.2vw, 1.55rem);
  font-weight: 800;
  letter-spacing: -0.03em;
  line-height: 1.15;
}
.blu-wordmark .w-blu { color: #00BFD6; }
.blu-wordmark .w-loy { color: #005BCA; }
.blu-top-sub {
  font-size: 0.8rem;
  color: #5F7B99;
  margin-top: 0.15rem;
  line-height: 1.35;
}
.blu-period-pill {
  background-color: #E6F8FB;
  color: #005BCA;
  border: 1px solid #C2EBF2;
  border-radius: 999px;
  padding: 0.34rem 0.88rem;
  font-size: 0.75rem;
  font-weight: 700;
  white-space: nowrap;
}

/* Hero Banner Gradient */
.blu-hero {
  background: linear-gradient(135deg, #0B2545 0%, #005BCA 58%, #009EB5 100%);
  color: #FFFFFF;
  padding: 1.6rem 1.85rem;
  border-radius: 16px;
  margin-bottom: 1.1rem;
  box-shadow: 0 6px 18px rgba(0, 91, 202, 0.14);
}
.blu-hero-eyebrow {
  font-size: 0.75rem;
  font-weight: 600;
  color: #AEEEF6;
  margin: 0;
}
.blu-hero-title {
  margin: 0.25rem 0 0;
  font-size: 1.65rem;
  font-weight: 800;
  letter-spacing: -0.02em;
  color: #FFFFFF;
  line-height: 1.2;
}
.blu-kpi-grid {
  margin-top: 1.35rem;
  padding-top: 1.25rem;
  border-top: 1px solid rgba(255, 255, 255, 0.18);
  display: grid;
  grid-template-columns: repeat(6, minmax(0, 1fr));
  gap: 1.15rem 1.25rem;
}
.blu-kpi-label {
  font-size: 0.7rem;
  font-weight: 500;
  color: #C8EFF6;
  display: block;
}
.blu-kpi-value {
  font-size: 1.35rem;
  font-weight: 800;
  color: #FFFFFF;
  display: block;
  margin-top: 0.22rem;
  font-variant-numeric: tabular-nums;
  line-height: 1.2;
  white-space: nowrap;
}
.blu-kpi-sub {
  font-size: 0.68rem;
  color: rgba(255, 255, 255, 0.78);
  display: block;
  margin-top: 0.15rem;
}

/* Header di dalam kartu */
.blu-card-title {
  font-size: 0.98rem;
  font-weight: 700;
  color: #0B2545;
  margin: 0;
  line-height: 1.3;
}
.blu-card-sub {
  font-size: 0.76rem;
  color: #5F7B99;
  margin: 0.18rem 0 0.65rem;
  line-height: 1.4;
}

/* Panel Dampak Promo (Beranda) */
.blu-list-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
  padding: 0.72rem 0;
  border-bottom: 1px solid #EBF2F8;
}
.blu-list-row:last-child { border-bottom: none; padding-bottom: 0; }
.blu-list-row:first-child { padding-top: 0.2rem; }
.blu-list-row.is-dim { opacity: 0.45; }
.blu-list-main {
  font-size: 0.85rem;
  font-weight: 600;
  color: #0B2545;
  margin: 0;
}
.blu-list-sub {
  font-size: 0.73rem;
  color: #5F7B99;
  margin: 0.1rem 0 0;
}
.blu-delta-pos {
  font-size: 0.78rem;
  font-weight: 700;
  color: #005BCA;
  white-space: nowrap;
  font-variant-numeric: tabular-nums;
}
.blu-delta-neg {
  font-size: 0.78rem;
  font-weight: 700;
  color: #DC2626;
  white-space: nowrap;
  font-variant-numeric: tabular-nums;
}
.blu-card-foot {
  margin-top: 0.9rem;
  padding-top: 0.75rem;
  border-top: 1px solid #EBF2F8;
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 0.76rem;
  color: #5F7B99;
}
.blu-card-foot strong {
  color: #0B2545;
  font-variant-numeric: tabular-nums;
}

/* Progress bar Kanal */
.blu-prog-item { margin-bottom: 0.78rem; }
.blu-prog-item:last-child { margin-bottom: 0; }
.blu-prog-head {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  font-size: 0.78rem;
  margin-bottom: 0.28rem;
  gap: 0.5rem;
}
.blu-prog-name { font-weight: 600; color: #1C3A5E; }
.blu-prog-val { color: #4A6785; font-variant-numeric: tabular-nums; white-space: nowrap; }
.blu-prog-track {
  width: 100%;
  height: 9px;
  background-color: #EBF3FA;
  border-radius: 999px;
  overflow: hidden;
}
.blu-prog-fill {
  height: 100%;
  border-radius: 999px;
}

/* Legend ringkas */
.blu-legend {
  display: flex;
  flex-wrap: wrap;
  gap: 0.85rem 1.25rem;
  font-size: 0.74rem;
  color: #5F7B99;
  padding-top: 0.5rem;
  border-top: 1px solid #EBF2F8;
  margin-top: 0.25rem;
}
.blu-legend-item { display: inline-flex; align-items: center; gap: 0.4rem; }
.blu-dot {
  width: 10px;
  height: 10px;
  border-radius: 3px;
  display: inline-block;
}
.blu-line-swatch {
  width: 14px;
  height: 3px;
  border-radius: 999px;
  display: inline-block;
}

/* Kartu Ringkasan 4 Kolom (Promo / Usia / Highlights) */
.blu-grid-4 {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 0.9rem;
  margin-bottom: 1.1rem;
}
.blu-grid-2 {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 0.9rem;
  margin-bottom: 1.1rem;
}
.blu-stat-card {
  background-color: #FFFFFF;
  border: 1px solid #D9E6F2;
  border-radius: 14px;
  padding: 1rem 1.15rem;
  position: relative;
  overflow: hidden;
  box-shadow: 0 1px 3px rgba(11, 37, 69, 0.04);
}
.blu-stat-accent {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
}
.blu-stat-label {
  font-size: 0.73rem;
  font-weight: 600;
  color: #5F7B99;
  margin: 0;
}
.blu-stat-val {
  font-size: 1.5rem;
  font-weight: 800;
  margin: 0.3rem 0 0;
  font-variant-numeric: tabular-nums;
  line-height: 1.15;
}
.blu-stat-cap {
  font-size: 0.73rem;
  color: #4A6785;
  margin: 0.25rem 0 0;
  line-height: 1.35;
}

/* Status tag tipis */
.blu-tag {
  display: inline-block;
  font-size: 0.68rem;
  font-weight: 700;
  padding: 0.16rem 0.5rem;
  border-radius: 6px;
}
.blu-tag-pos { background-color: #E6F8FB; color: #007B8F; }
.blu-tag-mid { background-color: #EBF3FA; color: #005BCA; }
.blu-tag-neg { background-color: #FEE2E2; color: #B91C1C; }

/* Kartu Rekomendasi */
.blu-action-card {
  background-color: #FFFFFF;
  border: 1px solid #D9E6F2;
  border-radius: 14px;
  padding: 1.1rem 1.25rem;
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 1rem;
  box-shadow: 0 1px 3px rgba(11, 37, 69, 0.04);
}
.blu-action-cat {
  font-size: 0.7rem;
  font-weight: 700;
  color: #00A3E0;
  text-transform: uppercase;
  letter-spacing: 0.03em;
}
.blu-action-title {
  font-size: 0.96rem;
  font-weight: 700;
  color: #0B2545;
  margin: 0.18rem 0 0.3rem;
}
.blu-action-desc {
  font-size: 0.79rem;
  color: #4A6785;
  margin: 0;
  line-height: 1.45;
}
.blu-action-metric {
  text-align: right;
  flex-shrink: 0;
}
.blu-action-mlabel {
  font-size: 0.66rem;
  color: #7D95AF;
  display: block;
  white-space: nowrap;
}
.blu-action-mval {
  font-size: 0.82rem;
  font-weight: 800;
  color: #0B2545;
  display: block;
  margin-top: 0.15rem;
  white-space: nowrap;
  font-variant-numeric: tabular-nums;
}

/* Strip Cakupan Laporan */
.blu-scope-bar {
  background-color: #FFFFFF;
  border: 1px solid #D9E6F2;
  border-radius: 14px;
  padding: 0.95rem 1.25rem;
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 0.75rem;
  box-shadow: 0 1px 3px rgba(11, 37, 69, 0.04);
}
.blu-scope-item {
  border-left: 1px solid #EBF2F8;
  padding-left: 1rem;
}
.blu-scope-item:first-child { border-left: none; padding-left: 0; }
.blu-scope-label { font-size: 0.7rem; color: #5F7B99; display: block; }
.blu-scope-val { font-size: 0.9rem; font-weight: 700; color: #0B2545; display: block; margin-top: 0.15rem; }

/* Tabel Formal */
.blu-table-wrap {
  width: 100%;
  overflow-x: auto;
}
.blu-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.81rem;
}
.blu-table th {
  text-align: left;
  font-size: 0.71rem;
  font-weight: 700;
  color: #5F7B99;
  padding: 0.65rem 0.75rem;
  border-bottom: 1.5px solid #D9E6F2;
  background-color: #F8FBFE;
  white-space: nowrap;
}
.blu-table th.num, .blu-table td.num { text-align: right; font-variant-numeric: tabular-nums; }
.blu-table td {
  padding: 0.68rem 0.75rem;
  border-bottom: 1px solid #EBF2F8;
  color: #1C3A5E;
  vertical-align: top;
}
.blu-table tr:last-child td { border-bottom: none; }
.blu-table td.bold { font-weight: 700; color: #0B2545; }

/* Judul Halaman Tab */
.blu-page-title {
  font-size: clamp(1.25rem, 2.4vw, 1.55rem);
  font-weight: 800;
  color: #0B2545;
  margin: 0;
  letter-spacing: -0.02em;
  line-height: 1.25;
}
.blu-page-sub {
  font-size: 0.82rem;
  color: #5F7B99;
  margin: 0.25rem 0 1rem;
  line-height: 1.45;
}
.blu-section-title {
  font-size: 1rem;
  font-weight: 700;
  color: #0B2545;
  margin: 0.25rem 0 0.75rem;
}

/* Responsif untuk laptop sedang & ponsel */
@media (max-width: 1080px) {
  .blu-kpi-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .blu-grid-4 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 680px) {
  .block-container,
  [data-testid="stMainBlockContainer"],
  [data-testid="stAppViewBlockContainer"] { padding-top: 0.9rem !important; padding-left: 0.85rem !important; padding-right: 0.85rem !important; }
  .blu-topbar { padding: 0.85rem 1rem; align-items: flex-start; }
  .blu-period-pill { font-size: 0.71rem; padding: 0.26rem 0.7rem; }
  .stTabs [data-baseweb="tab"],
  button[data-baseweb="tab"],
  [data-testid="stTabs"] [role="tab"] { padding: 0.48rem 0.78rem !important; font-size: 0.8rem !important; }
  .stTabs [data-baseweb="tab"] p,
  [data-testid="stTabs"] [role="tab"] p { font-size: 0.8rem !important; }
  .blu-hero { padding: 1.25rem; }
  .blu-hero-title { font-size: 1.32rem; }
  .blu-kpi-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0.9rem; }
  .blu-grid-4, .blu-grid-2 { grid-template-columns: 1fr; }
  .blu-scope-bar { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .blu-scope-item { border-left: none; padding-left: 0; }
  .blu-action-card { flex-direction: column; }
  .blu-action-metric { text-align: left; }
}
</style>
"""

st.markdown(
    "\n".join(line.strip() for line in CUSTOM_CSS.splitlines() if line.strip()),
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Utilitas Pemformatan & Tema Grafik Plotly
# ---------------------------------------------------------------------------
def fmt_num(val) -> str:
    return f"{int(round(val)):,}".replace(",", ".")


def fmt_pct(val: float, decimals: int = 1, signed: bool = False) -> str:
    if signed:
        if val > 0:
            return f"+{val:.{decimals}f}%".replace(".", ",")
        if val < 0:
            return f"−{abs(val):.{decimals}f}%".replace(".", ",")
    return f"{val:.{decimals}f}%".replace(".", ",")


def render_html(html: str) -> None:
    """Meratakan setiap baris HTML agar tidak dianggap blok kode oleh Markdown."""
    cleaned = "\n".join(line.strip() for line in html.splitlines() if line.strip())
    st.markdown(cleaned, unsafe_allow_html=True)


def style_fig(fig: go.Figure, height: int = 330, margin: dict | None = None) -> go.Figure:
    fig.update_layout(
        template="plotly_white",
        height=height,
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(family="Inter, Segoe UI, Roboto, sans-serif", color=BLU_TEXT, size=12),
        margin=margin or dict(l=16, r=16, t=24, b=16),
        hoverlabel=dict(bgcolor=BLU_NAVY, font_color="#FFFFFF", bordercolor=BLU_NAVY, font_size=12),
    )
    fig.update_xaxes(showgrid=False, linecolor="#C2D6E9", tickfont=dict(color=BLU_TEXT, size=11))
    fig.update_yaxes(gridcolor=BLU_BORDER, gridwidth=1, zeroline=False, tickfont=dict(color=BLU_SLATE, size=11))
    return fig


PLOT_CONFIG = {"displayModeBar": False, "responsive": True}

# ---------------------------------------------------------------------------
# Dataset Laporan Tahun 2025
# ---------------------------------------------------------------------------
MONTH_NAMES = [
    "Januari", "Februari", "Maret", "April", "Mei", "Juni",
    "Juli", "Agustus", "September", "Oktober", "November", "Desember",
]

MONTHLY_DF = pd.DataFrame([
    {"Bulan": "Jan", "Nama Bulan": "Januari", "No": 1, "Periode": "Jan–Mar", "Transaksi": 3722, "Poin": 25120, "Nasabah Aktif": 386, "Penukaran Poin (%)": 28.70, "QRIS": 1108, "Transfer Keluar": 714, "Top Up E-Wallet": 673, "Promo": "Reguler"},
    {"Bulan": "Feb", "Nama Bulan": "Februari", "No": 2, "Periode": "Jan–Mar", "Transaksi": 3391, "Poin": 23080, "Nasabah Aktif": 383, "Penukaran Poin (%)": 51.60, "QRIS": 994, "Transfer Keluar": 708, "Top Up E-Wallet": 593, "Promo": "Reguler"},
    {"Bulan": "Mar", "Nama Bulan": "Maret", "No": 3, "Periode": "Jan–Mar", "Transaksi": 4792, "Poin": 40044, "Nasabah Aktif": 395, "Penukaran Poin (%)": 18.40, "QRIS": 2138, "Transfer Keluar": 746, "Top Up E-Wallet": 706, "Promo": "Double Poin QRIS"},
    {"Bulan": "Apr", "Nama Bulan": "April", "No": 4, "Periode": "Apr–Jun", "Transaksi": 3652, "Poin": 24940, "Nasabah Aktif": 384, "Penukaran Poin (%)": 24.68, "QRIS": 1170, "Transfer Keluar": 752, "Top Up E-Wallet": 596, "Promo": "Reguler"},
    {"Bulan": "Mei", "Nama Bulan": "Mei", "No": 5, "Periode": "Apr–Jun", "Transaksi": 3802, "Poin": 25680, "Nasabah Aktif": 381, "Penukaran Poin (%)": 51.40, "QRIS": 1124, "Transfer Keluar": 800, "Top Up E-Wallet": 710, "Promo": "Reguler"},
    {"Bulan": "Jun", "Nama Bulan": "Juni", "No": 6, "Periode": "Apr–Jun", "Transaksi": 3940, "Poin": 29488, "Nasabah Aktif": 380, "Penukaran Poin (%)": 26.47, "QRIS": 1150, "Transfer Keluar": 768, "Top Up E-Wallet": 875, "Promo": "Gebyar Top Up E-Wallet"},
    {"Bulan": "Jul", "Nama Bulan": "Juli", "No": 7, "Periode": "Jul–Sep", "Transaksi": 3857, "Poin": 25510, "Nasabah Aktif": 376, "Penukaran Poin (%)": 42.63, "QRIS": 1195, "Transfer Keluar": 763, "Top Up E-Wallet": 675, "Promo": "Reguler"},
    {"Bulan": "Agu", "Nama Bulan": "Agustus", "No": 8, "Periode": "Jul–Sep", "Transaksi": 3938, "Poin": 25690, "Nasabah Aktif": 374, "Penukaran Poin (%)": 44.22, "QRIS": 1237, "Transfer Keluar": 775, "Top Up E-Wallet": 682, "Promo": "Reguler"},
    {"Bulan": "Sep", "Nama Bulan": "September", "No": 9, "Periode": "Jul–Sep", "Transaksi": 3665, "Poin": 25140, "Nasabah Aktif": 368, "Penukaran Poin (%)": 34.17, "QRIS": 1094, "Transfer Keluar": 781, "Top Up E-Wallet": 649, "Promo": "Bayar Tagihan Berhadiah"},
    {"Bulan": "Okt", "Nama Bulan": "Oktober", "No": 10, "Periode": "Okt–Des", "Transaksi": 3704, "Poin": 25290, "Nasabah Aktif": 364, "Penukaran Poin (%)": 36.83, "QRIS": 1155, "Transfer Keluar": 769, "Top Up E-Wallet": 624, "Promo": "Reguler"},
    {"Bulan": "Nov", "Nama Bulan": "November", "No": 11, "Periode": "Okt–Des", "Transaksi": 3605, "Poin": 24430, "Nasabah Aktif": 369, "Penukaran Poin (%)": 37.40, "QRIS": 1124, "Transfer Keluar": 737, "Top Up E-Wallet": 608, "Promo": "Reguler"},
    {"Bulan": "Des", "Nama Bulan": "Desember", "No": 12, "Periode": "Okt–Des", "Transaksi": 4555, "Poin": 37594, "Nasabah Aktif": 375, "Penukaran Poin (%)": 20.09, "QRIS": 1824, "Transfer Keluar": 795, "Top Up E-Wallet": 702, "Promo": "Year End Double Poin"},
])

CHANNEL_DATA = [
    {"Kanal": "blu Mobile App", "Volume": 25024, "Porsi": 53.7, "Cakupan": "Transfer Keluar, Top Up E-Wallet, Bayar/Beli di blu, Uang Elektronik, Valas, Asuransi"},
    {"Kanal": "QRIS blu", "Volume": 15313, "Porsi": 32.8, "Cakupan": "Transaksi QRIS"},
    {"Kanal": "Aplikasi Partner", "Volume": 2468, "Porsi": 5.3, "Cakupan": "bluPayment Partner"},
    {"Kanal": "bluDebit Card", "Volume": 2100, "Porsi": 4.5, "Cakupan": "Debit Offline"},
    {"Kanal": "bluVirtual Card", "Volume": 1718, "Porsi": 3.7, "Cakupan": "Debit Online"},
]

PROMO_DATA = [
    {"Nama": "Double Poin QRIS", "Bulan": "Maret", "Sasaran": "Transaksi QRIS", "Reguler": 1082, "Realisasi": 2138, "Perubahan": 97.6, "Status": "Sangat Efektif"},
    {"Nama": "Year End Double Poin", "Bulan": "Desember", "Sasaran": "Transaksi QRIS", "Reguler": 1141, "Realisasi": 1824, "Perubahan": 59.9, "Status": "Sangat Efektif"},
    {"Nama": "Gebyar Top Up E-Wallet", "Bulan": "Juni", "Sasaran": "Top Up E-Wallet", "Reguler": 693, "Realisasi": 875, "Perubahan": 26.4, "Status": "Efektif"},
    {"Nama": "Bayar Tagihan Berhadiah", "Bulan": "September", "Sasaran": "Bayar/Beli di blu", "Reguler": 412, "Realisasi": 393, "Perubahan": -4.5, "Status": "Perlu Evaluasi"},
]

LOYALTY_DF = pd.DataFrame([
    {"Level": "bluNewbie", "Syarat Saldo": "< Rp1 juta", "Kuota Hadiah": 11, "Jumlah Nasabah": 107, "Porsi (%)": 26.8, "Kuota Terpakai (%)": 22.2},
    {"Level": "bluPro", "Syarat Saldo": "Rp1 jt – < Rp10 jt", "Kuota Hadiah": 32, "Jumlah Nasabah": 185, "Porsi (%)": 46.3, "Kuota Terpakai (%)": 19.7},
    {"Level": "bluGrande", "Syarat Saldo": "Rp10 jt – < Rp50 jt", "Kuota Hadiah": 65, "Jumlah Nasabah": 76, "Porsi (%)": 19.0, "Kuota Terpakai (%)": 15.9},
    {"Level": "bluElite", "Syarat Saldo": "Rp50 jt – < Rp500 jt", "Kuota Hadiah": 120, "Jumlah Nasabah": 23, "Porsi (%)": 5.8, "Kuota Terpakai (%)": 11.0},
    {"Level": "bluRoyal", "Syarat Saldo": "≥ Rp500 juta", "Kuota Hadiah": 140, "Jumlah Nasabah": 9, "Porsi (%)": 2.3, "Kuota Terpakai (%)": 9.0},
])

PIVOT_DF = pd.DataFrame({
    "Bayar/Beli di blu": [1297, 1826, 1238, 586],
    "bluInsurance": [19, 82, 45, 18],
    "Beli Valas": [208, 308, 104, 57],
    "bluPayment Partner": [742, 1099, 417, 210],
    "Debit Offline": [643, 937, 338, 182],
    "Debit Online": [510, 793, 281, 134],
    "Top Up E-Wallet": [4029, 3072, 694, 298],
    "Top Up Uang Elektronik": [629, 907, 357, 142],
    "Transaksi QRIS": [5550, 6306, 2340, 1117],
    "Transfer Keluar": [1976, 4117, 2018, 997],
}, index=["18–24 th", "25–34 th", "35–44 th", "45+ th"])

MARCH_SLICE = [
    ("Transaksi QRIS", 2138, 44.6),
    ("Transfer Keluar", 746, 15.6),
    ("Top Up E-Wallet", 706, 14.7),
    ("Bayar/Beli di blu", 422, 8.8),
    ("bluPayment Partner", 210, 4.4),
    ("Lainnya (5 aktivitas)", 570, 11.9),
]

# ---------------------------------------------------------------------------
# Filter Periode Ringkas & Header Web Utama (Responsif Laptop & Mobile)
# ---------------------------------------------------------------------------
header_slot = st.empty()

with st.container(border=True):
    f_start, f_end = st.columns(2, gap="small")
    with f_start:
        start_m = st.selectbox("Bulan Awal (2025)", MONTH_NAMES, index=0, key="start_month")
    with f_end:
        end_m = st.selectbox("Bulan Akhir (2025)", MONTH_NAMES, index=11, key="end_month")

i_start, i_end = MONTH_NAMES.index(start_m), MONTH_NAMES.index(end_m)
lo, hi = (i_start, i_end) if i_start <= i_end else (i_end, i_start)
selected_month_names = MONTH_NAMES[lo : hi + 1]
filtered_monthly = MONTHLY_DF[MONTHLY_DF["Nama Bulan"].isin(selected_month_names)].copy()
is_full_year = len(filtered_monthly) == 12

if is_full_year:
    period_label = "Januari – Desember 2025 (12 bulan)"
elif lo == hi:
    period_label = f"{MONTH_NAMES[lo]} 2025 (1 bulan)"
else:
    period_label = f"{MONTH_NAMES[lo]} – {MONTH_NAMES[hi]} 2025 ({len(selected_month_names)} bulan)"

with header_slot:
    render_html(f"""
    <div class="blu-topbar">
      <div class="blu-brand-group">
        <div class="blu-wordmark"><span class="w-blu">blu</span><span class="w-loy">Loyalty</span></div>
        <div class="blu-top-sub">Laporan Kinerja Program Loyalitas blu by BCA Digital</div>
      </div>
      <span class="blu-period-pill">{period_label}</span>
    </div>
    """)

# ---------------------------------------------------------------------------
# Navigasi Tab Horizontal (4 Tab Utama)
# ---------------------------------------------------------------------------
tab_home, tab_perf, tab_explore, tab_rec = st.tabs([
    "Beranda",
    "Promo & Transaksi",
    "Loyalitas & Pola",
    "Rekomendasi",
])

# ===========================================================================
# TAB 1: BERANDA
# ===========================================================================
with tab_home:
    tx_total = int(filtered_monthly["Transaksi"].sum())
    pts_total = int(filtered_monthly["Poin"].sum())
    avg_redemption = float(filtered_monthly["Penukaran Poin (%)"].mean())
    est_value = 12.54 if is_full_year else (tx_total * 268985) / 1e9
    active_val = 400 if is_full_year else int(filtered_monthly["Nasabah Aktif"].max())
    active_sub = "nasabah unik (2025)" if is_full_year else "tertinggi pada periode"
    red_str = "33,09%" if is_full_year else fmt_pct(avg_redemption, 1)
    red_sub = "dari poin diperoleh" if is_full_year else "rata-rata periode"
    val_str = f"Rp{est_value:.2f} M".replace(".", ",")

    render_html(f"""
    <div class="blu-hero">
      <p class="blu-hero-eyebrow">Ringkasan Eksekutif · {period_label}</p>
      <h1 class="blu-hero-title">Kinerja Program Loyalitas blu</h1>
      <div class="blu-kpi-grid">
        <div>
          <span class="blu-kpi-label">Volume Transaksi</span>
          <span class="blu-kpi-value">{fmt_num(tx_total)}</span>
          <span class="blu-kpi-sub">transaksi tercatat</span>
        </div>
        <div>
          <span class="blu-kpi-label">Nilai Transaksi</span>
          <span class="blu-kpi-value">{val_str}</span>
          <span class="blu-kpi-sub">rata-rata Rp269 rb/transaksi</span>
        </div>
        <div>
          <span class="blu-kpi-label">Nasabah Aktif</span>
          <span class="blu-kpi-value">{fmt_num(active_val)}</span>
          <span class="blu-kpi-sub">{active_sub}</span>
        </div>
        <div>
          <span class="blu-kpi-label">Perolehan Poin</span>
          <span class="blu-kpi-value">{fmt_num(pts_total)}</span>
          <span class="blu-kpi-sub">bluPoin diperoleh</span>
        </div>
        <div>
          <span class="blu-kpi-label">Saldo Poin Akhir</span>
          <span class="blu-kpi-value">388.207</span>
          <span class="blu-kpi-sub">posisi 31 Des 2025</span>
        </div>
        <div>
          <span class="blu-kpi-label">Penukaran Poin</span>
          <span class="blu-kpi-value">{red_str}</span>
          <span class="blu-kpi-sub">{red_sub}</span>
        </div>
      </div>
    </div>
    """)

    col_trend, col_promo = st.columns([7, 4], gap="medium")
    with col_trend:
        with st.container(border=True):
            th1, th2 = st.columns([3, 2])
            with th1:
                render_html("""
                <p class="blu-card-title">Tren Transaksi &amp; Perolehan bluPoin</p>
                <p class="blu-card-sub">Puncak aktivitas tercatat pada periode promo (Maret, Juni, dan Desember)</p>
                """)
            with th2:
                trend_mode = st.radio(
                    "Tampilan Periode",
                    ["Per Bulan", "Per 3 Bulan"],
                    horizontal=True,
                    label_visibility="collapsed",
                    key="home_trend_mode",
                )

            if trend_mode == "Per Bulan":
                x_vals = filtered_monthly["Bulan"].tolist()
                y_tx = filtered_monthly["Transaksi"].tolist()
                y_pts = filtered_monthly["Poin"].tolist()
                bar_colors = [BLU_TURQ if p != "Reguler" else BLU_SOFT_BAR for p in filtered_monthly["Promo"]]
            else:
                q_df = filtered_monthly.groupby("Periode", as_index=False, sort=False).agg(
                    Transaksi=("Transaksi", "sum"),
                    Poin=("Poin", "sum"),
                )
                x_vals = q_df["Periode"].tolist()
                y_tx = q_df["Transaksi"].tolist()
                y_pts = q_df["Poin"].tolist()
                bar_colors = [BLU_BLUE] * len(x_vals)

            fig_trend = make_subplots(specs=[[{"secondary_y": True}]])
            fig_trend.add_trace(
                go.Bar(
                    x=x_vals,
                    y=y_tx,
                    name="Volume Transaksi",
                    marker_color=bar_colors,
                    marker_line_width=0,
                    hovertemplate="%{x}: <b>%{y:,.0f}</b> transaksi<extra></extra>",
                ),
                secondary_y=False,
            )
            fig_trend.add_trace(
                go.Scatter(
                    x=x_vals,
                    y=y_pts,
                    name="Perolehan bluPoin",
                    mode="lines+markers",
                    line=dict(color=BLU_BLUE, width=2.6),
                    marker=dict(size=7, color=BLU_BLUE),
                    hovertemplate="%{x}: <b>%{y:,.0f}</b> poin<extra></extra>",
                ),
                secondary_y=True,
            )
            style_fig(fig_trend, height=295, margin=dict(l=12, r=12, t=16, b=10))
            fig_trend.update_layout(showlegend=False, bargap=0.34)
            fig_trend.update_yaxes(title_text="", secondary_y=False, gridcolor=BLU_BORDER, range=[0, max(y_tx) * 1.18])
            fig_trend.update_yaxes(title_text="", secondary_y=True, showgrid=False, range=[0, max(y_pts) * 1.18])
            st.plotly_chart(fig_trend, use_container_width=True, config=PLOT_CONFIG)

            render_html("""
            <div class="blu-legend">
              <span class="blu-legend-item"><span class="blu-dot" style="background:#00BFD6;"></span>Bulan promo</span>
              <span class="blu-legend-item"><span class="blu-dot" style="background:#A6D8F5;"></span>Bulan reguler</span>
              <span class="blu-legend-item"><span class="blu-line-swatch" style="background:#005BCA;"></span>Perolehan bluPoin</span>
            </div>
            """)

    with col_promo:
        with st.container(border=True):
            rows_html = []
            for p in PROMO_DATA:
                dim_cls = "" if p["Bulan"] in selected_month_names else " is-dim"
                delta_cls = "blu-delta-pos" if p["Perubahan"] > 0 else "blu-delta-neg"
                delta_txt = f"Naik {fmt_pct(p['Perubahan'], 1, True)}" if p["Perubahan"] > 0 else f"Turun {fmt_pct(abs(p['Perubahan']), 1)}"
                rows_html.append(f"""
                <div class="blu-list-row{dim_cls}">
                  <div>
                    <p class="blu-list-main">{p['Nama']}</p>
                    <p class="blu-list-sub">{p['Bulan']} · {p['Sasaran']}</p>
                  </div>
                  <span class="{delta_cls}">{delta_txt}</span>
                </div>
                """)
            render_html(f"""
            <p class="blu-card-title">Dampak Program Promo</p>
            <p class="blu-card-sub">Perubahan transaksi dibanding rata-rata bulan reguler</p>
            {''.join(rows_html)}
            <div class="blu-card-foot">
              <span>Pemanfaatan kuota hadiah (2025)</span>
              <strong>16,34%</strong>
            </div>
            """)

    st.markdown("<div style='height:0.65rem;'></div>", unsafe_allow_html=True)

    col_ch, col_tier = st.columns([5, 6], gap="medium")
    with col_ch:
        with st.container(border=True):
            bars_html = []
            for idx, ch in enumerate(CHANNEL_DATA):
                bar_color = BLU_BLUE if idx == 0 else (BLU_TURQ if idx == 1 else BLU_SLATE)
                bars_html.append(f"""
                <div class="blu-prog-item">
                  <div class="blu-prog-head">
                    <span class="blu-prog-name">{ch['Kanal']}</span>
                    <span class="blu-prog-val">{fmt_num(ch['Volume'])} · {fmt_pct(ch['Porsi'], 1)}</span>
                  </div>
                  <div class="blu-prog-track">
                    <div class="blu-prog-fill" style="width:{ch['Porsi']}%; background:{bar_color};"></div>
                  </div>
                </div>
                """)
            render_html(f"""
            <p class="blu-card-title">Kanal Transaksi (Aplikasi &amp; Kartu)</p>
            <p class="blu-card-sub">Didominasi blu Mobile App &amp; QRIS blu (86,5% dari 46.623 transaksi)</p>
            <div style="margin-top:0.85rem;">{''.join(bars_html)}</div>
            """)

    with col_tier:
        with st.container(border=True):
            render_html("""
            <p class="blu-card-title">Distribusi Nasabah per Level Loyalitas</p>
            <p class="blu-card-sub">Mayoritas berada pada level bluPro (185 dari 400 nasabah)</p>
            """)
            tier_colors = [BLU_TURQ, BLU_BLUE, BLU_SLATE, BLU_SLATE, BLU_SLATE]
            fig_tier_mini = go.Figure(
                go.Bar(
                    x=LOYALTY_DF["Level"],
                    y=LOYALTY_DF["Jumlah Nasabah"],
                    marker_color=tier_colors,
                    text=[f"{int(v)}" for v in LOYALTY_DF["Jumlah Nasabah"]],
                    textposition="outside",
                    cliponaxis=False,
                    hovertemplate="%{x}: <b>%{y}</b> nasabah<extra></extra>",
                )
            )
            style_fig(fig_tier_mini, height=225, margin=dict(l=8, r=8, t=18, b=8))
            fig_tier_mini.update_layout(bargap=0.38)
            fig_tier_mini.update_yaxes(range=[0, 225])
            st.plotly_chart(fig_tier_mini, use_container_width=True, config=PLOT_CONFIG)

# ===========================================================================
# TAB 2: PROMO & TRANSAKSI
# ===========================================================================
with tab_perf:
    render_html("""
    <h1 class="blu-page-title">Promo &amp; Transaksi</h1>
    <p class="blu-page-sub">Evaluasi dampak empat program promo dan kontribusi masing-masing kanal sepanjang 2025</p>
    """)

    promo_cards = []
    for p in PROMO_DATA:
        if p["Perubahan"] >= 50:
            accent, val_color, tag_cls = BLU_BLUE, BLU_BLUE, "blu-tag-pos"
        elif p["Perubahan"] > 0:
            accent, val_color, tag_cls = BLU_TURQ, "#007B8F", "blu-tag-mid"
        else:
            accent, val_color, tag_cls = BLU_RED, BLU_RED, "blu-tag-neg"
        promo_cards.append(f"""
        <div class="blu-stat-card">
          <span class="blu-stat-accent" style="background:{accent};"></span>
          <p class="blu-stat-label">{p['Bulan']} · {p['Sasaran']}</p>
          <p class="blu-stat-val" style="color:{val_color};">{fmt_pct(p['Perubahan'], 1, True)}</p>
          <p class="blu-stat-cap"><strong>{p['Nama']}</strong><br>{fmt_num(p['Reguler'])} → {fmt_num(p['Realisasi'])} transaksi</p>
          <div style="margin-top:0.55rem;"><span class="blu-tag {tag_cls}">{p['Status']}</span></div>
        </div>
        """)
    render_html(f'<div class="blu-grid-4">{"".join(promo_cards)}</div>')

    cp1, cp2 = st.columns([6, 5], gap="medium")
    with cp1:
        with st.container(border=True):
            render_html("""
            <p class="blu-card-title">Tiga Aktivitas Terbesar per Bulan</p>
            <p class="blu-card-sub">Perbandingan volume QRIS, Transfer Keluar, dan Top Up E-Wallet</p>
            """)
            fig_stack = go.Figure()
            fig_stack.add_trace(go.Bar(x=filtered_monthly["Bulan"], y=filtered_monthly["QRIS"], name="Transaksi QRIS", marker_color=BLU_BLUE))
            fig_stack.add_trace(go.Bar(x=filtered_monthly["Bulan"], y=filtered_monthly["Transfer Keluar"], name="Transfer Keluar", marker_color=BLU_TURQ))
            fig_stack.add_trace(go.Bar(x=filtered_monthly["Bulan"], y=filtered_monthly["Top Up E-Wallet"], name="Top Up E-Wallet", marker_color=BLU_LIGHT))
            style_fig(fig_stack, height=320, margin=dict(l=12, r=12, t=22, b=10))
            fig_stack.update_layout(
                barmode="stack",
                bargap=0.32,
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0, font=dict(size=11)),
            )
            st.plotly_chart(fig_stack, use_container_width=True, config=PLOT_CONFIG)

    with cp2:
        with st.container(border=True):
            render_html("""
            <p class="blu-card-title">Dampak Kenaikan per Program Promo</p>
            <p class="blu-card-sub">Perubahan persentase dibanding rata-rata bulan reguler</p>
            """)
            p_sorted = sorted(PROMO_DATA, key=lambda d: d["Perubahan"])
            p_colors = [BLU_RED if d["Perubahan"] < 0 else (BLU_BLUE if d["Perubahan"] >= 50 else BLU_TURQ) for d in p_sorted]
            fig_uplift = go.Figure(
                go.Bar(
                    y=[d["Nama"] for d in p_sorted],
                    x=[d["Perubahan"] for d in p_sorted],
                    orientation="h",
                    marker_color=p_colors,
                    text=[fmt_pct(d["Perubahan"], 1, True) for d in p_sorted],
                    textposition="outside",
                    cliponaxis=False,
                    hovertemplate="%{y}: <b>%{x:+.1f}%</b><extra></extra>",
                )
            )
            style_fig(fig_uplift, height=320, margin=dict(l=10, r=42, t=22, b=12))
            fig_uplift.update_layout(showlegend=False, bargap=0.4)
            fig_uplift.update_xaxes(range=[-28, 126], showgrid=True, gridcolor=BLU_BORDER, zeroline=True, zerolinecolor="#94ADC7")
            fig_uplift.update_yaxes(showgrid=False)
            st.plotly_chart(fig_uplift, use_container_width=True, config=PLOT_CONFIG)

    st.markdown("<div style='height:0.65rem;'></div>", unsafe_allow_html=True)

    with st.container(border=True):
        ch_rows = []
        for ch in CHANNEL_DATA:
            ch_rows.append(f"""
            <tr>
              <td class="bold">{ch['Kanal']}</td>
              <td>{ch['Cakupan']}</td>
              <td class="num bold">{fmt_num(ch['Volume'])}</td>
              <td class="num">{fmt_pct(ch['Porsi'], 1)}</td>
            </tr>
            """)
        render_html(f"""
        <p class="blu-card-title">Ringkasan Transaksi per Kanal Layanan</p>
        <p class="blu-card-sub">Akumulasi sepanjang Januari – Desember 2025 (46.623 transaksi)</p>
        <div class="blu-table-wrap">
          <table class="blu-table">
            <thead>
              <tr>
                <th>Kanal Layanan</th>
                <th>Aktivitas Tercakup</th>
                <th class="num">Volume Transaksi</th>
                <th class="num">Porsi</th>
              </tr>
            </thead>
            <tbody>{''.join(ch_rows)}</tbody>
          </table>
        </div>
        """)

# ===========================================================================
# TAB 3: LOYALITAS & POLA
# ===========================================================================
with tab_explore:
    render_html("""
    <h1 class="blu-page-title">Loyalitas &amp; Pola Nasabah</h1>
    <p class="blu-page-sub">Sebaran tingkatan bluLoyalty, pemanfaatan kuota hadiah, serta kebiasaan transaksi per usia</p>
    """)

    sub_loy, sub_pola = st.tabs(["Level Loyalitas & Poin", "Pola Usia & Waktu"])

    with sub_loy:
        cl1, cl2 = st.columns(2, gap="medium")
        with cl1:
            with st.container(border=True):
                render_html("""
                <p class="blu-card-title">Sebaran Nasabah per Level</p>
                <p class="blu-card-sub">Terkonsentrasi pada level bluPro (185 nasabah / 46,3%)</p>
                """)
                fig_loy_cnt = go.Figure(
                    go.Bar(
                        x=LOYALTY_DF["Level"],
                        y=LOYALTY_DF["Jumlah Nasabah"],
                        marker_color=[BLU_TURQ, BLU_BLUE, BLU_MID, BLU_LIGHT, "#B9D7F0"],
                        text=[f"{int(r['Jumlah Nasabah'])} ({fmt_pct(r['Porsi (%)'], 1)})" for _, r in LOYALTY_DF.iterrows()],
                        textposition="outside",
                        cliponaxis=False,
                        hovertemplate="%{x}: <b>%{y}</b> nasabah<extra></extra>",
                    )
                )
                style_fig(fig_loy_cnt, height=295, margin=dict(l=12, r=12, t=24, b=10))
                fig_loy_cnt.update_layout(bargap=0.38)
                fig_loy_cnt.update_yaxes(range=[0, 232])
                st.plotly_chart(fig_loy_cnt, use_container_width=True, config=PLOT_CONFIG)

        with cl2:
            with st.container(border=True):
                render_html("""
                <p class="blu-card-title">Pemanfaatan Kuota Hadiah</p>
                <p class="blu-card-sub">Cenderung menurun pada tingkatan level yang lebih tinggi</p>
                """)
                fig_quota = go.Figure(
                    go.Bar(
                        x=LOYALTY_DF["Level"],
                        y=LOYALTY_DF["Kuota Terpakai (%)"],
                        marker_color=[BLU_TURQ, BLU_SKY, BLU_MID, BLU_BLUE, BLU_LIGHT],
                        text=[fmt_pct(v, 1) for v in LOYALTY_DF["Kuota Terpakai (%)"]],
                        textposition="outside",
                        cliponaxis=False,
                        hovertemplate="%{x}: <b>%{y:.1f}%</b> terpakai<extra></extra>",
                    )
                )
                style_fig(fig_quota, height=295, margin=dict(l=12, r=12, t=24, b=10))
                fig_quota.update_layout(bargap=0.38)
                fig_quota.update_yaxes(range=[0, 27.5], ticksuffix="%")
                st.plotly_chart(fig_quota, use_container_width=True, config=PLOT_CONFIG)

        st.markdown("<div style='height:0.65rem;'></div>", unsafe_allow_html=True)

        with st.container(border=True):
            render_html("""
            <p class="blu-card-title">Rasio Penukaran Poin per Bulan</p>
            <p class="blu-card-sub">Rata-rata tahunan berada pada angka 33,09% dan cenderung menurun saat bulan promo berlangsung</p>
            """)
            fig_red = go.Figure(
                go.Scatter(
                    x=filtered_monthly["Bulan"],
                    y=filtered_monthly["Penukaran Poin (%)"],
                    mode="lines+markers+text",
                    line=dict(color=BLU_BLUE, width=2.8),
                    marker=dict(
                        size=8,
                        color=[BLU_TURQ if p != "Reguler" else BLU_BLUE for p in filtered_monthly["Promo"]],
                        line=dict(color="#FFFFFF", width=1.5),
                    ),
                    text=[fmt_pct(v, 0) for v in filtered_monthly["Penukaran Poin (%)"]],
                    textposition="top center",
                    textfont=dict(size=10, color=BLU_TEXT),
                    hovertemplate="%{x}: <b>%{y:.2f}%</b><extra></extra>",
                )
            )
            style_fig(fig_red, height=265, margin=dict(l=12, r=12, t=26, b=10))
            fig_red.update_yaxes(range=[0, 62], ticksuffix="%")
            st.plotly_chart(fig_red, use_container_width=True, config=PLOT_CONFIG)

        st.markdown("<div style='height:0.65rem;'></div>", unsafe_allow_html=True)

        with st.container(border=True):
            loy_rows = []
            for _, r in LOYALTY_DF.iterrows():
                loy_rows.append(f"""
                <tr>
                  <td class="bold">{r['Level']}</td>
                  <td>{r['Syarat Saldo']}</td>
                  <td class="num">{int(r['Kuota Hadiah'])} kuota/bulan</td>
                  <td class="num bold">{int(r['Jumlah Nasabah'])} ({fmt_pct(r['Porsi (%)'], 1)})</td>
                  <td class="num">{fmt_pct(r['Kuota Terpakai (%)'], 1)}</td>
                </tr>
                """)
            render_html(f"""
            <p class="blu-card-title">Ketentuan Level &amp; Pemanfaatan Hadiah bluLoyalty</p>
            <p class="blu-card-sub">Posisi sebaran nasabah per Desember 2025</p>
            <div class="blu-table-wrap">
              <table class="blu-table">
                <thead>
                  <tr>
                    <th>Level</th>
                    <th>Syarat Saldo Rata-rata</th>
                    <th class="num">Kuota Hadiah</th>
                    <th class="num">Jumlah Nasabah</th>
                    <th class="num">Kuota Terpakai</th>
                  </tr>
                </thead>
                <tbody>{''.join(loy_rows)}</tbody>
              </table>
            </div>
            """)

    with sub_pola:
        age_totals = PIVOT_DF.sum(axis=1)
        grand_total = int(age_totals.sum())
        age_colors = [BLU_SKY, BLU_BLUE, BLU_MID, BLU_LIGHT]
        age_cards = []
        for idx, (age_lbl, tot) in enumerate(age_totals.items()):
            share = (tot / grand_total) * 100
            top_act = PIVOT_DF.loc[age_lbl].idxmax()
            age_cards.append(f"""
            <div class="blu-stat-card">
              <span class="blu-stat-accent" style="background:{age_colors[idx]};"></span>
              <p class="blu-stat-label">Usia {age_lbl}</p>
              <p class="blu-stat-val" style="color:{BLU_NAVY};">{fmt_num(tot)}</p>
              <p class="blu-stat-cap">{fmt_pct(share, 1)} porsi · Terbanyak: <strong>{top_act}</strong></p>
            </div>
            """)
        render_html(f'<div class="blu-grid-4">{"".join(age_cards)}</div>')

        pa1, pa2 = st.columns([6, 5], gap="medium")
        with pa1:
            with st.container(border=True):
                sel_h1, sel_h2 = st.columns([3, 2])
                with sel_h1:
                    render_html("""
                    <p class="blu-card-title">Peringkat Aktivitas Transaksi</p>
                    <p class="blu-card-sub">Urutan jenis transaksi terbanyak sesuai kelompok usia</p>
                    """)
                with sel_h2:
                    selected_age = st.selectbox(
                        "Kelompok Usia",
                        ["Semua Usia"] + list(PIVOT_DF.index),
                        index=2,
                        key="explore_age_select",
                    )

                if selected_age == "Semua Usia":
                    age_series = PIVOT_DF.sum(axis=0).sort_values(ascending=True)
                else:
                    age_series = PIVOT_DF.loc[selected_age].sort_values(ascending=True)

                total_sel = float(age_series.sum())
                fig_act = go.Figure(
                    go.Bar(
                        y=list(age_series.index),
                        x=[int(v) for v in age_series.values],
                        orientation="h",
                        marker_color=[BLU_BLUE if i >= len(age_series) - 2 else (BLU_TURQ if i == len(age_series) - 3 else BLU_LIGHT) for i in range(len(age_series))],
                        text=[f"{fmt_num(v)} ({fmt_pct((v / total_sel) * 100, 1)})" for v in age_series.values],
                        textposition="outside",
                        cliponaxis=False,
                        hovertemplate="%{y}: <b>%{x:,.0f}</b> transaksi<extra></extra>",
                    )
                )
                style_fig(fig_act, height=345, margin=dict(l=8, r=70, t=12, b=10))
                fig_act.update_layout(bargap=0.3)
                fig_act.update_xaxes(range=[0, float(age_series.max()) * 1.32], showgrid=True, gridcolor=BLU_BORDER)
                fig_act.update_yaxes(showgrid=False)
                st.plotly_chart(fig_act, use_container_width=True, config=PLOT_CONFIG)

        with pa2:
            with st.container(border=True):
                mar_bars = []
                for name, cnt, pct in MARCH_SLICE:
                    bar_c = BLU_BLUE if name == "Transaksi QRIS" else (BLU_TURQ if name in ("Transfer Keluar", "Top Up E-Wallet") else BLU_LIGHT)
                    mar_bars.append(f"""
                    <div class="blu-prog-item">
                      <div class="blu-prog-head">
                        <span class="blu-prog-name">{name}</span>
                        <span class="blu-prog-val">{fmt_num(cnt)} · {fmt_pct(pct, 1)}</span>
                      </div>
                      <div class="blu-prog-track">
                        <div class="blu-prog-fill" style="width:{min(pct * 1.85, 100):.1f}%; background:{bar_c};"></div>
                      </div>
                    </div>
                    """)
                render_html(f"""
                <p class="blu-card-title">Sorotan Bulan Promo Maret 2025</p>
                <p class="blu-card-sub">Total 4.792 transaksi — lonjakan QRIS mencapai 44,6% dari seluruh aktivitas</p>
                <div style="margin-top:0.95rem;">{''.join(mar_bars)}</div>
                <div class="blu-card-foot">
                  <span>Perolehan bluPoin Maret</span>
                  <strong>40.044 poin</strong>
                </div>
                """)

        st.markdown("<div style='height:0.65rem;'></div>", unsafe_allow_html=True)

        with st.container(border=True):
            gt1, gt2 = st.columns([3, 2])
            with gt1:
                render_html("""
                <p class="blu-card-title">Volume Transaksi Sepanjang Waktu</p>
                <p class="blu-card-sub">Ringkasan periode aktif sesuai rentang bulan yang dipilih</p>
                """)
            with gt2:
                time_mode = st.radio(
                    "Skala Waktu",
                    ["Per Bulan", "Per 3 Bulan"],
                    horizontal=True,
                    label_visibility="collapsed",
                    key="explore_time_mode",
                )
            if time_mode == "Per 3 Bulan":
                q_sum = filtered_monthly.groupby("Periode", as_index=False, sort=False)["Transaksi"].sum()
                fig_time = go.Figure(
                    go.Bar(
                        x=q_sum["Periode"],
                        y=q_sum["Transaksi"],
                        marker_color=BLU_NAVY,
                        text=[fmt_num(v) for v in q_sum["Transaksi"]],
                        textposition="outside",
                        cliponaxis=False,
                    )
                )
                style_fig(fig_time, height=265, margin=dict(l=12, r=12, t=24, b=10))
                fig_time.update_layout(bargap=0.45)
                fig_time.update_yaxes(range=[0, float(q_sum["Transaksi"].max()) * 1.2])
            else:
                fig_time = go.Figure(
                    go.Bar(
                        x=filtered_monthly["Bulan"],
                        y=filtered_monthly["Transaksi"],
                        marker_color=[BLU_TURQ if p != "Reguler" else BLU_BLUE for p in filtered_monthly["Promo"]],
                        text=[fmt_num(v) for v in filtered_monthly["Transaksi"]],
                        textposition="outside",
                        cliponaxis=False,
                    )
                )
                style_fig(fig_time, height=265, margin=dict(l=12, r=12, t=24, b=10))
                fig_time.update_layout(bargap=0.35)
                fig_time.update_yaxes(range=[0, float(filtered_monthly["Transaksi"].max()) * 1.2])
            st.plotly_chart(fig_time, use_container_width=True, config=PLOT_CONFIG)

# ===========================================================================
# TAB 4: REKOMENDASI
# ===========================================================================
with tab_rec:
    render_html("""
    <h1 class="blu-page-title">Rekomendasi Strategis</h1>
    <p class="blu-page-sub">Temuan utama dan empat langkah prioritas tahun 2025</p>

    <div class="blu-grid-4">
      <div class="blu-stat-card">
        <span class="blu-stat-accent" style="background:#00BFD6;"></span>
        <p class="blu-stat-label">Promo QRIS Maret</p>
        <p class="blu-stat-val" style="color:#005BCA;">+97,6%</p>
        <p class="blu-stat-cap">Lonjakan tertinggi 2025</p>
      </div>
      <div class="blu-stat-card">
        <span class="blu-stat-accent" style="background:#005BCA;"></span>
        <p class="blu-stat-label">Aplikasi &amp; QRIS blu</p>
        <p class="blu-stat-val" style="color:#005BCA;">86,5%</p>
        <p class="blu-stat-cap">Dominasi volume transaksi</p>
      </div>
      <div class="blu-stat-card">
        <span class="blu-stat-accent" style="background:#00A3E0;"></span>
        <p class="blu-stat-label">Poin Ditukar</p>
        <p class="blu-stat-val" style="color:#007B8F;">33,09%</p>
        <p class="blu-stat-cap">Sisa akhir 388.207 poin</p>
      </div>
      <div class="blu-stat-card">
        <span class="blu-stat-accent" style="background:#7CBBE8;"></span>
        <p class="blu-stat-label">Kuota Hadiah Terpakai</p>
        <p class="blu-stat-val" style="color:#0B2545;">16,34%</p>
        <p class="blu-stat-cap">Terendah di bluRoyal (9,0%)</p>
      </div>
    </div>

    <p class="blu-section-title">Langkah Prioritas</p>
    <div class="blu-grid-2">
      <div class="blu-action-card">
        <div>
          <span class="blu-action-cat">Promo</span>
          <h3 class="blu-action-title">Fokus Promo QRIS</h3>
          <p class="blu-action-desc">Perluas Double Poin QRIS; tinjau ulang promo Bayar Tagihan.</p>
        </div>
        <div class="blu-action-metric">
          <span class="blu-action-mlabel">Dampak QRIS vs Tagihan</span>
          <span class="blu-action-mval">+97,6% / −4,5%</span>
        </div>
      </div>
      <div class="blu-action-card">
        <div>
          <span class="blu-action-cat">Poin</span>
          <h3 class="blu-action-title">Dorong Penukaran Poin</h3>
          <p class="blu-action-desc">Tambahkan insentif tukar poin tepat setelah bulan promo.</p>
        </div>
        <div class="blu-action-metric">
          <span class="blu-action-mlabel">Saldo Poin Akhir</span>
          <span class="blu-action-mval">388.207 poin</span>
        </div>
      </div>
      <div class="blu-action-card">
        <div>
          <span class="blu-action-cat">Kanal</span>
          <h3 class="blu-action-title">Perkuat Kartu &amp; Mitra</h3>
          <p class="blu-action-desc">Tingkatkan promosi bluDebit, bluVirtual, dan aplikasi mitra.</p>
        </div>
        <div class="blu-action-metric">
          <span class="blu-action-mlabel">Porsi Saat Ini</span>
          <span class="blu-action-mval">13,5%</span>
        </div>
      </div>
      <div class="blu-action-card">
        <div>
          <span class="blu-action-cat">Loyalitas</span>
          <h3 class="blu-action-title">Segarkan Hadiah Level Tinggi</h3>
          <p class="blu-action-desc">Sesuaikan manfaat agar menarik bagi bluElite dan bluRoyal.</p>
        </div>
        <div class="blu-action-metric">
          <span class="blu-action-mlabel">Kuota Terpakai</span>
          <span class="blu-action-mval">9,0% – 11,0%</span>
        </div>
      </div>
    </div>

    <div class="blu-scope-bar">
      <div class="blu-scope-item">
        <span class="blu-scope-label">Nasabah</span>
        <span class="blu-scope-val">400 orang</span>
      </div>
      <div class="blu-scope-item">
        <span class="blu-scope-label">Transaksi Valid</span>
        <span class="blu-scope-val">46.623</span>
      </div>
      <div class="blu-scope-item">
        <span class="blu-scope-label">Wilayah</span>
        <span class="blu-scope-val">8 kota utama</span>
      </div>
      <div class="blu-scope-item">
        <span class="blu-scope-label">Periode</span>
        <span class="blu-scope-val">Jan – Des 2025</span>
      </div>
    </div>
    """)
