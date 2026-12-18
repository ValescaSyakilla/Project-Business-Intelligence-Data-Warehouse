"""
Laporan Interaktif Program Loyalitas blu (2025)
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

st.set_page_config(
    page_title="bluLoyalty · Laporan Kinerja 2025",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
      .blu-hero {
        background: linear-gradient(135deg, #0B2545 0%, #005BCA 55%, #009EB5 100%);
        color: #FFFFFF;
        padding: 1.5rem 2rem;
        border-radius: 16px;
        margin-bottom: 1.25rem;
      }
      .blu-hero h1 { margin: 0; font-size: 1.75rem; font-weight: 800; color: #FFFFFF; }
      .blu-hero p { margin: 0.25rem 0 0; font-size: 0.85rem; color: #C8EFF6; }
    </style>
    """,
    unsafe_allow_html=True,
)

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

CHANNEL_DF = pd.DataFrame([
    {"Kanal": "blu Mobile App", "Volume Transaksi": 25024, "Porsi (%)": 53.7},
    {"Kanal": "QRIS blu", "Volume Transaksi": 15313, "Porsi (%)": 32.8},
    {"Kanal": "Aplikasi Partner", "Volume Transaksi": 2468, "Porsi (%)": 5.3},
    {"Kanal": "bluDebit Card", "Volume Transaksi": 2100, "Porsi (%)": 4.5},
    {"Kanal": "bluVirtual Card", "Volume Transaksi": 1718, "Porsi (%)": 3.7},
])

PROMO_DF = pd.DataFrame([
    {"Nama Promo": "Double Poin QRIS", "Bulan": "Maret", "Sasaran": "Transaksi QRIS", "Rata-rata Bulan Reguler": 1082, "Realisasi Bulan Promo": 2138, "Perubahan (%)": 97.6},
    {"Nama Promo": "Year End Double Poin", "Bulan": "Desember", "Sasaran": "Transaksi QRIS", "Rata-rata Bulan Reguler": 1141, "Realisasi Bulan Promo": 1824, "Perubahan (%)": 59.9},
    {"Nama Promo": "Gebyar Top Up E-Wallet", "Bulan": "Juni", "Sasaran": "Top Up E-Wallet", "Rata-rata Bulan Reguler": 693, "Realisasi Bulan Promo": 875, "Perubahan (%)": 26.4},
    {"Nama Promo": "Bayar Tagihan Berhadiah", "Bulan": "September", "Sasaran": "Bayar/Beli di blu", "Rata-rata Bulan Reguler": 412, "Realisasi Bulan Promo": 393, "Perubahan (%)": -4.5},
])

LOYALTY_DF = pd.DataFrame([
    {"Level": "bluNewbie", "Syarat Saldo Bulanan": "< Rp1 juta", "Kuota Hadiah": 11, "Jumlah Nasabah": 107, "Porsi (%)": 26.8, "Kuota Terpakai (%)": 22.2},
    {"Level": "bluPro", "Syarat Saldo Bulanan": "Rp1 jt – < Rp10 jt", "Kuota Hadiah": 32, "Jumlah Nasabah": 185, "Porsi (%)": 46.3, "Kuota Terpakai (%)": 19.7},
    {"Level": "bluGrande", "Syarat Saldo Bulanan": "Rp10 jt – < Rp50 jt", "Kuota Hadiah": 65, "Jumlah Nasabah": 76, "Porsi (%)": 19.0, "Kuota Terpakai (%)": 15.9},
    {"Level": "bluElite", "Syarat Saldo Bulanan": "Rp50 jt – < Rp500 jt", "Kuota Hadiah": 120, "Jumlah Nasabah": 23, "Porsi (%)": 5.8, "Kuota Terpakai (%)": 11.0},
    {"Level": "bluRoyal", "Syarat Saldo Bulanan": "≥ Rp500 juta", "Kuota Hadiah": 140, "Jumlah Nasabah": 9, "Porsi (%)": 2.3, "Kuota Terpakai (%)": 9.0},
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

RECOMMENDATION_DF = pd.DataFrame([
    {"Fokus": "Promo", "Langkah": "Perluas Double Poin QRIS; evaluasi promo Bayar Tagihan.", "Acuan": "+97,6% / −4,5%"},
    {"Fokus": "Poin", "Langkah": "Beri insentif tukar poin setelah bulan promo.", "Acuan": "388.207 poin"},
    {"Fokus": "Kanal", "Langkah": "Perkuat promosi kartu & aplikasi mitra.", "Acuan": "13,5% porsi"},
    {"Fokus": "Loyalitas", "Langkah": "Segarkan hadiah untuk bluElite dan bluRoyal.", "Acuan": "9,0% – 11,0%"},
])

# ---------------------------------------------------------------------------
# Header & Pemilih Periode Ringkas
# ---------------------------------------------------------------------------
st.markdown(
    """
    <div class="blu-hero">
      <h1>Kinerja Program Loyalitas blu</h1>
      <p>Januari – Desember 2025</p>
    </div>
    """,
    unsafe_allow_html=True,
)

c_from, c_to = st.columns(2)
with c_from:
    start_m = st.selectbox("Bulan Awal (2025)", MONTH_NAMES, index=0)
with c_to:
    end_m = st.selectbox("Bulan Akhir (2025)", MONTH_NAMES, index=11)
i_start, i_end = MONTH_NAMES.index(start_m), MONTH_NAMES.index(end_m)
lo, hi = (i_start, i_end) if i_start <= i_end else (i_end, i_start)
selected_month_names = MONTH_NAMES[lo : hi + 1]

filtered_monthly = MONTHLY_DF[MONTHLY_DF["Nama Bulan"].isin(selected_month_names)]
is_full_year = len(filtered_monthly) == 12

# ---------------------------------------------------------------------------
# Navigasi Tab Horizontal (4 Tab Eksekutif)
# ---------------------------------------------------------------------------
tab_home, tab_perf, tab_explore, tab_rec = st.tabs([
    "Beranda",
    "Promo & Transaksi",
    "Loyalitas & Pola",
    "Rekomendasi",
])

with tab_home:
    tx_total = int(filtered_monthly["Transaksi"].sum())
    pts_total = int(filtered_monthly["Poin"].sum())
    avg_redemption = float(filtered_monthly["Penukaran Poin (%)"].mean())
    est_value = 12.54 if is_full_year else (tx_total * 268985) / 1e9
    active_val = 400 if is_full_year else int(filtered_monthly["Nasabah Aktif"].max())

    c1, c2, c3, c4, c5, c6 = st.columns(6)
    c1.metric("Volume Transaksi", f"{tx_total:,}".replace(",", "."))
    c2.metric("Nilai Transaksi", f"Rp{est_value:.2f} M".replace(".", ","))
    c3.metric("Nasabah Aktif", f"{active_val} nasabah")
    c4.metric("Perolehan Poin", f"{pts_total:,}".replace(",", "."))
    c5.metric("Saldo Poin Akhir", "388.207")
    c6.metric("Penukaran Poin", "33,09%" if is_full_year else f"{avg_redemption:.1f}%".replace(".", ","))

    col_l, col_r = st.columns([3, 2])
    with col_l:
        st.subheader("Tren Transaksi & Perolehan bluPoin")
        st.caption("Warna biru toska menandai periode promo (Maret, Juni, dan Desember).")
        bar_colors = ["#00BFD6" if k != "Reguler" else "#A6D8F5" for k in filtered_monthly["Promo"]]
        fig = make_subplots(specs=[[{"secondary_y": True}]])
        fig.add_trace(go.Bar(x=filtered_monthly["Bulan"], y=filtered_monthly["Transaksi"], name="Volume Transaksi", marker_color=bar_colors), secondary_y=False)
        fig.add_trace(go.Scatter(x=filtered_monthly["Bulan"], y=filtered_monthly["Poin"], name="Perolehan bluPoin", mode="lines+markers", line=dict(color="#005BCA", width=2.5)), secondary_y=True)
        fig.update_layout(height=360, legend=dict(orientation="h", y=1.12))
        st.plotly_chart(fig, use_container_width=True)
    with col_r:
        st.subheader("Kanal Transaksi (Aplikasi & Kartu)")
        fig_ch = px.bar(CHANNEL_DF.sort_values("Volume Transaksi"), x="Volume Transaksi", y="Kanal", orientation="h", text="Porsi (%)", color_discrete_sequence=["#005BCA"])
        fig_ch.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
        fig_ch.update_layout(height=360)
        st.plotly_chart(fig_ch, use_container_width=True)

with tab_perf:
    st.subheader("Evaluasi Dampak Program Promo (%)")
    st.caption("Persentase perubahan volume transaksi terhadap rata-rata bulan reguler.")
    fig_promo = px.bar(PROMO_DF, x="Nama Promo", y="Perubahan (%)", color="Perubahan (%)", color_continuous_scale=["#dc2626", "#f59e0b", "#00BFD6", "#005BCA"], text="Perubahan (%)")
    fig_promo.update_traces(texttemplate="%{text:+.1f}%", textposition="outside")
    st.plotly_chart(fig_promo, use_container_width=True)
    st.dataframe(PROMO_DF, use_container_width=True, hide_index=True)

with tab_explore:
    sub_loy, sub_pola = st.tabs(["Level Loyalitas & Poin", "Pola Usia & Waktu"])
    with sub_loy:
        c1, c2 = st.columns(2)
        with c1:
            st.caption("Sebaran Nasabah per Level (terkonsentrasi pada bluPro)")
            st.plotly_chart(px.bar(LOYALTY_DF, x="Level", y="Jumlah Nasabah", text="Porsi (%)", color_discrete_sequence=["#005BCA"]), use_container_width=True)
        with c2:
            st.caption("Pemanfaatan Kuota Hadiah (menurun pada level lebih tinggi)")
            st.plotly_chart(
                px.bar(
                    LOYALTY_DF,
                    x="Level",
                    y="Kuota Terpakai (%)",
                    text="Kuota Terpakai (%)",
                    color="Level",
                    color_discrete_sequence=["#00BFD6", "#00A3E0", "#007ED6", "#005BCA", "#7CBBE8"],
                ).update_layout(showlegend=False),
                use_container_width=True,
            )
        st.caption("Rasio Penukaran Poin per Bulan (rata-rata setahun 33,09%)")
        st.plotly_chart(px.line(filtered_monthly, x="Bulan", y="Penukaran Poin (%)", markers=True, color_discrete_sequence=["#005BCA"]), use_container_width=True)
    with sub_pola:
        selected_age = st.selectbox(
            "Pilih Kelompok Usia",
            ["Semua Usia"] + list(PIVOT_DF.index),
            index=2,
        )
        if selected_age == "Semua Usia":
            age_series = PIVOT_DF.sum(axis=0).sort_values(ascending=True)
        else:
            age_series = PIVOT_DF.loc[selected_age].sort_values(ascending=True)
        act_df = age_series.reset_index()
        act_df.columns = ["Aktivitas", "Jumlah Transaksi"]
        st.caption(f"Peringkat aktivitas transaksi terbanyak ({selected_age})")
        fig_act = px.bar(
            act_df,
            x="Jumlah Transaksi",
            y="Aktivitas",
            orientation="h",
            text="Jumlah Transaksi",
            color_discrete_sequence=["#005BCA"],
        )
        fig_act.update_traces(textposition="outside")
        fig_act.update_layout(height=380)
        st.plotly_chart(fig_act, use_container_width=True)

        level = st.radio("Tampilan Grafik Waktu", ["Per Bulan", "Per 3 Bulan"], horizontal=True)
        if level == "Per 3 Bulan":
            st.plotly_chart(px.bar(filtered_monthly.groupby("Periode", as_index=False, sort=False)["Transaksi"].sum(), x="Periode", y="Transaksi", text="Transaksi", color_discrete_sequence=["#0B2545"]), use_container_width=True)
        else:
            st.plotly_chart(px.bar(filtered_monthly, x="Bulan", y="Transaksi", text="Transaksi", color_discrete_sequence=["#00BFD6"]), use_container_width=True)

with tab_rec:
    st.subheader("Kesimpulan & Rekomendasi Strategis")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Nasabah Tercatat", "400 nasabah")
    m2.metric("Transaksi Valid", "46.623")
    m3.metric("Cakupan Wilayah", "8 kota utama")
    m4.metric("Periode Analisis", "Jan – Des 2025")
    st.dataframe(RECOMMENDATION_DF, use_container_width=True, hide_index=True)
