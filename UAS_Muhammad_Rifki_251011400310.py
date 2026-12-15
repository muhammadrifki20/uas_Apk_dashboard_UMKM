import os
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components

# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================
st.set_page_config(
    page_title="Dashboard Marketing UMKM",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==========================================
# 2. CSS: FONT HITAM TEBAL + ALERT PUTIH TEBAL
# ==========================================
st.markdown("""
<style>
    /* ===== BACKGROUND GAMBAR UMKM ===== */
    .stApp {
        background-image: linear-gradient(rgba(241, 245, 249, 0.72), rgba(241, 245, 249, 0.72)),
                          url("https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?auto=format&fit=crop&w=1920&q=80");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        background-repeat: no-repeat;
        color: #000000 !important;
    }
    header[data-testid="stHeader"] { background: transparent !important; height: 0px !important; }

    /* ===== SEMUA TEKS AREA UTAMA: HITAM (KECUALI ALERT) ===== */
    .stApp { color: #000000 !important; }
    .stApp :not([data-testid="stAlert"]):not([data-testid="stSidebar"]) {
        color: #000000;
    }

    /* ===== TOMBOL ☰ POJOK KIRI ATAS ===== */
    button[data-testid="stExpandSidebarButton"],
    button[data-testid="stSidebarCollapsedControl"],
    [data-testid="collapsedControl"] {
        display: flex !important; visibility: visible !important; opacity: 1 !important;
        position: fixed !important; top: 14px !important; left: 14px !important;
        z-index: 9999999 !important; background: #2563eb !important; color: #ffffff !important;
        border: none !important; border-radius: 10px !important; padding: 8px 12px !important;
        box-shadow: 0 4px 14px rgba(37, 99, 235, 0.4) !important;
    }
    button[data-testid="stExpandSidebarButton"] svg,
    button[data-testid="stSidebarCollapsedControl"] svg,
    [data-testid="collapsedControl"] svg { fill: #ffffff !important; color: #ffffff !important; }
    button[data-testid="stSidebarCollapseButton"] svg { fill: #ffffff !important; color: #ffffff !important; }

    /* ===== SIDEBAR GELAP: TEKS PUTIH ===== */
    section[data-testid="stSidebar"] {
        background: rgba(30, 41, 59, 0.94) !important;
        backdrop-filter: blur(8px);
        border-right: 2px solid #334155 !important;
        box-shadow: 2px 0 12px rgba(15, 23, 42, 0.25);
    }
    section[data-testid="stSidebar"] * {
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
    }
    section[data-testid="stSidebar"] h2 {
        color: #ffffff !important; font-size: 1.15rem !important;
        font-weight: 800 !important; border-bottom: 2px solid #475569; padding-bottom: 6px;
    }
    section[data-testid="stSidebar"] label {
        color: #ffffff !important; font-weight: 800 !important; font-size: 0.88rem !important;
    }
    section[data-testid="stSidebar"] [data-testid="stCaptionContainer"],
    section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] *,
    section[data-testid="stSidebar"] .stCaption,
    section[data-testid="stSidebar"] .stCaption * {
        color: #ffffff !important; -webkit-text-fill-color: #ffffff !important;
        font-weight: 800 !important; opacity: 1 !important;
    }
    section[data-testid="stSidebar"] div[data-baseweb="select"] { position: relative; }
    section[data-testid="stSidebar"] div[data-baseweb="select"] > div {
        background-color: #0f172a !important; border: 1.5px solid #94a3b8 !important;
        border-radius: 10px !important; padding-right: 2rem !important;
    }
    section[data-testid="stSidebar"] div[data-baseweb="select"] span,
    section[data-testid="stSidebar"] div[data-baseweb="select"] div {
        color: #ffffff !important; -webkit-text-fill-color: #ffffff !important; font-weight: 900 !important;
    }
    section[data-testid="stSidebar"] div[data-baseweb="select"] svg {
        color: #ffffff !important; fill: #ffffff !important; opacity: 1 !important; stroke-width: 3px !important;
    }
    section[data-testid="stSidebar"] div[data-baseweb="select"]::after {
        content: "▼"; position: absolute; right: 14px; top: 50%; transform: translateY(-50%);
        color: #ffffff !important; font-size: 0.85rem; font-weight: 900; pointer-events: none;
    }
    section[data-testid="stSidebar"] .stSlider [role="slider"] {
        background-color: #38bdf8 !important; border-color: #38bdf8 !important;
    }
    section[data-testid="stSidebar"] div[data-testid="stAlert"] {
        background-color: #1d4ed8 !important; border: 2px solid #93c5fd !important; border-radius: 10px !important;
    }
    section[data-testid="stSidebar"] div[data-testid="stAlert"] *,
    section[data-testid="stSidebar"] div[data-testid="stAlert"] p {
        color: #ffffff !important; -webkit-text-fill-color: #ffffff !important;
        font-weight: 900 !important; opacity: 1 !important;
    }

    /* ===== HEADER UTAMA: HITAM TEBAL ===== */
    .main-title {
        font-size: 2.1rem; font-weight: 900; color: #000000 !important;
        margin-bottom: 0.2rem;
        border-left: 6px solid #2563eb; padding-left: 14px;
        background: rgba(255, 255, 255, 0.85); backdrop-filter: blur(4px);
        border-radius: 8px; padding-top: 6px; padding-bottom: 6px;
    }
    .main-title span { color: #000000 !important; font-weight: 900; }
    .sub-title {
        color: #000000 !important; font-size: 0.98rem; margin-bottom: 1.4rem; padding-left: 14px;
        background: rgba(255, 255, 255, 0.78); border-radius: 6px;
        display: inline-block; padding: 4px 10px; font-weight: 800;
    }

    /* ===== KARTU KPI: HITAM TEBAL ===== */
    .kpi-card {
        border-radius: 14px; padding: 1.15rem 1.3rem;
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.08);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        height: 100%; border: 1px solid rgba(15, 23, 42, 0.06);
        border-left-width: 6px; backdrop-filter: blur(6px);
    }
    .kpi-card:hover { transform: translateY(-4px); box-shadow: 0 10px 24px rgba(37, 99, 235, 0.18); }
    .kpi-label {
        font-size: 0.78rem; font-weight: 900; text-transform: uppercase;
        letter-spacing: 0.6px; color: #000000 !important;
    }
    .kpi-value {
        font-size: 1.75rem; font-weight: 900; margin-top: 0.3rem;
        color: #000000 !important;
    }

    /* ===== KOTAK GRUP: HITAM TEBAL ===== */
    .group-box {
        border-radius: 16px; padding: 1.2rem 1.4rem; margin-bottom: 1.2rem;
        background: rgba(255, 255, 255, 0.96) !important;
        backdrop-filter: blur(6px); box-shadow: 0 4px 16px rgba(15, 23, 42, 0.08);
    }
    .group-box * { color: #000000 !important; -webkit-text-fill-color: #000000 !important; }
    .group-title {
        font-size: 1.05rem; font-weight: 900; margin-bottom: 0.7rem;
        color: #000000 !important;
    }

    /* ===== TAB NAVIGASI: HITAM TEBAL ===== */
    div[data-testid="stTabs"] button[data-baseweb="tab"] {
        background-color: #f1f5f9 !important;
        border: 1.5px solid #64748b !important;
        border-radius: 10px !important;
        padding: 10px 18px !important;
    }
    div[data-testid="stTabs"] button[data-baseweb="tab"] * {
        color: #000000 !important;
        -webkit-text-fill-color: #000000 !important;
        font-weight: 900 !important;
        opacity: 1 !important;
        fill: #000000 !important;
    }
    div[data-testid="stTabs"] button[data-baseweb="tab"]:hover {
        background-color: #e2e8f0 !important;
    }
    div[data-testid="stTabs"] button[aria-selected="true"] {
        background: #2563eb !important;
        border-color: #1d4ed8 !important;
    }
    div[data-testid="stTabs"] button[aria-selected="true"] * {
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
        font-weight: 900 !important;
    }

    /* ===== ALERT UTAMA: PAKSA TEKS PUTIH TEBAL ===== */
    div[data-testid="stAlert"],
    div[data-baseweb="notification"] {
        border-radius: 12px !important;
        padding: 0.9rem 1.1rem !important;
        font-weight: 800 !important;
    }

    /* WARNING (peringatan CTR) */
    div[data-testid="stAlert"]:has(svg[aria-label="warning"]),
    div[data-baseweb="notification"]:has(svg[aria-label="warning"]) {
        background-color: #92400e !important;
        border: 1.5px solid #f59e0b !important;
    }
    div[data-testid="stAlert"]:has(svg[aria-label="warning"]) *,
    div[data-testid="stAlert"]:has(svg[aria-label="warning"]) p,
    div[data-testid="stAlert"]:has(svg[aria-label="warning"]) strong,
    div[data-testid="stAlert"]:has(svg[aria-label="warning"]) em,
    div[data-testid="stAlert"]:has(svg[aria-label="warning"]) span,
    div[data-baseweb="notification"]:has(svg[aria-label="warning"]) * {
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
        font-weight: 800 !important;
    }

    /* INFO (Rekomendasi Tindakan) */
    div[data-testid="stAlert"]:has(svg[aria-label="info"]),
    div[data-baseweb="notification"]:has(svg[aria-label="info"]) {
        background-color: #1e3a5f !important;
        border: 1.5px solid #0284c7 !important;
    }
    div[data-testid="stAlert"]:has(svg[aria-label="info"]) *,
    div[data-testid="stAlert"]:has(svg[aria-label="info"]) p,
    div[data-testid="stAlert"]:has(svg[aria-label="info"]) strong,
    div[data-testid="stAlert"]:has(svg[aria-label="info"]) em,
    div[data-testid="stAlert"]:has(svg[aria-label="info"]) span,
    div[data-baseweb="notification"]:has(svg[aria-label="info"]) * {
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
        font-weight: 800 !important;
    }

    /* SUCCESS */
    div[data-testid="stAlert"]:has(svg[aria-label="success"]),
    div[data-baseweb="notification"]:has(svg[aria-label="success"]) {
        background-color: #15803d !important;
        border: 1.5px solid #22c55e !important;
    }
    div[data-testid="stAlert"]:has(svg[aria-label="success"]) *,
    div[data-testid="stAlert"]:has(svg[aria-label="success"]) p,
    div[data-testid="stAlert"]:has(svg[aria-label="success"]) strong,
    div[data-testid="stAlert"]:has(svg[aria-label="success"]) em,
    div[data-testid="stAlert"]:has(svg[aria-label="success"]) span,
    div[data-baseweb="notification"]:has(svg[aria-label="success"]) * {
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
        font-weight: 800 !important;
    }

    /* Pastikan alert di area utama tidak tertimpa aturan hitam global */
    .stApp div[data-testid="stAlert"] p,
    .stApp div[data-testid="stAlert"] strong,
    .stApp div[data-testid="stAlert"] em,
    .stApp div[data-testid="stAlert"] span {
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
        font-weight: 800 !important;
    }

    /* ===== TOMBOL: PUTIH DI ATAS BIRU ===== */
    .stButton > button {
        background: linear-gradient(90deg, #2563eb, #4f46e5); color: #ffffff !important;
        border: none; border-radius: 10px; padding: 0.55rem 1.1rem;
        font-weight: 800; transition: 0.2s;
    }
    .stButton > button:hover { background: linear-gradient(90deg, #1d4ed8, #4338ca); transform: scale(1.02); }
    .stButton > button * { color: #ffffff !important; -webkit-text-fill-color: #ffffff !important; }

    [data-testid="stCaptionContainer"] {
        color: #000000 !important; -webkit-text-fill-color: #000000 !important; font-weight: 700 !important;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. SUARA SAMBUTAN OTOMATIS (COWOK CERIA)
# ==========================================
TEKS_SAMBUTAN = "Halo! Selamat datang di Dashboard Workflow Digital Marketing UMKM. Semoga harimu menyenangkan dan penuh semangat!"

components.html(f"""
<audio id="silentAudio" autoplay playsinline></audio>
<script>
    const teks = "{TEKS_SAMBUTAN}";
    let sudahBerbunyi = false;

    function pilihSuaraCowokCeria() {{
        const voices = window.speechSynthesis.getVoices();
        if (!voices || voices.length === 0) return null;

        let v = voices.find(x => x.lang && x.lang.toLowerCase().startsWith("id") &&
                                 /male|cowok|pria|ardi|andika|budi|dimas|agus/i.test(x.name));
        if (v) return v;

        v = voices.find(x => x.lang && x.lang.toLowerCase().startsWith("id"));
        if (v) return v;

        v = voices.find(x => /male|david|mark|guy|daniel|alex/i.test(x.name));
        if (v) return v;

        return voices[0];
    }}

    function ucapkanSambutan() {{
        if (!('speechSynthesis' in window) || sudahBerbunyi) return;
        try {{
            window.speechSynthesis.cancel();
            const u = new SpeechSynthesisUtterance(teks);
            u.lang = "id-ID";
            u.rate = 1.10;
            u.pitch = 1.30;
            u.volume = 1.0;
            const voice = pilihSuaraCowokCeria();
            if (voice) u.voice = voice;

            u.onstart = () => {{ sudahBerbunyi = true; }};
            window.speechSynthesis.speak(u);

            if (window.speechSynthesis.speaking || window.speechSynthesis.pending) {{
                sudahBerbunyi = true;
            }}
        }} catch (e) {{ console.log(e); }}
    }}

    let percobaan = 0;
    const timer = setInterval(function() {{
        ucapkanSambutan();
        percobaan++;
        if (sudahBerbunyi || percobaan > 30) {{
            clearInterval(timer);
        }}
    }}, 350);

    if (window.speechSynthesis) {{
        window.speechSynthesis.onvoiceschanged = function() {{
            if (!sudahBerbunyi) ucapkanSambutan();
        }};
    }}

    const putarSekali = function() {{
        if (!sudahBerbunyi) ucapkanSambutan();
    }};
    document.addEventListener("click", putarSekali, {{ once: true }});
    document.addEventListener("keydown", putarSekali, {{ once: true }});
    document.addEventListener("touchstart", putarSekali, {{ once: true }});
</script>
""", height=0)

if st.button("🔊 Putar Ulang Suara Sambutan"):
    components.html(f"""
    <script>
        if ('speechSynthesis' in window) {{
            window.speechSynthesis.cancel();
            const u = new SpeechSynthesisUtterance("{TEKS_SAMBUTAN}");
            u.lang = "id-ID";
            u.rate = 1.10;
            u.pitch = 1.30;
            u.volume = 1.0;
            window.speechSynthesis.speak(u);
        }}
    </script>
    """, height=0)

# ==========================================
# 4. LOAD / SIMPAN DATA
# ==========================================
CSV_FILE = "data_umkm.csv"

default_data = {
    "Tanggal": pd.to_datetime([
        "2025-01-01", "2025-01-02", "2025-01-03", "2025-01-04", "2025-01-05"
    ]).date,
    "Kampanye": ["Promo Akhir Tahun", "Promo Akhir Tahun", "Produk Baru", "Retargeting", "Produk Baru"],
    "Platform": ["Instagram Ads", "Facebook Ads", "TikTok Ads", "Google Ads", "Instagram Ads"],
    "Pengeluaran": [150000, 100000, 200000, 120000, 180000],
    "Tayangan": [5000, 4000, 8000, 3000, 6000],
    "Klik": [250, 180, 400, 150, 300],
    "Konversi": [12, 8, 20, 10, 15],
}

if os.path.exists(CSV_FILE):
    df = pd.read_csv(CSV_FILE)
    df["Tanggal"] = pd.to_datetime(df["Tanggal"]).dt.date
else:
    df = pd.DataFrame(default_data)
    df.to_csv(CSV_FILE, index=False)

def hitung_kpi(dataframe):
    d = dataframe.copy()
    d["CTR (%)"] = (d["Klik"] / d["Tayangan"].replace(0, 1) * 100).round(2)
    d["CPC (Rp)"] = (d["Pengeluaran"] / d["Klik"].replace(0, 1)).round(0)
    d["CPA (Rp)"] = (d["Pengeluaran"] / d["Konversi"].replace(0, 1)).round(0)
    d["ROAS"] = ((d["Konversi"] * 50000) / d["Pengeluaran"].replace(0, 1)).round(2)
    d["Status"] = d["CTR (%)"].apply(lambda x: "🔴 Perlu Optimasi" if x < 5 else "🟢 Berjalan Baik")
    d["Tindakan"] = d["CTR (%)"].apply(lambda x: "Perbaiki iklan/creative" if x < 5 else "Lanjutkan & evaluasi")
    return d

df = hitung_kpi(df)

# ==========================================
# 5. SIDEBAR FILTER
# ==========================================
with st.sidebar:
    st.markdown("## ⚙️ Filter Data")
    platform_list = ["Semua"] + sorted(df["Platform"].dropna().unique().tolist())
    pilih_platform = st.selectbox("Pilih Platform", platform_list)

    kampanye_list = ["Semua"] + sorted(df["Kampanye"].dropna().unique().tolist())
    pilih_kampanye = st.selectbox("Pilih Kampanye", kampanye_list)

    min_ctr = st.slider("CTR Minimal (%)", 0.0, 20.0, 0.0, 0.5)

    st.markdown("---")
    st.caption("Gunakan filter di atas untuk menyaring data.")

df_filter = df.copy()
if pilih_platform != "Semua":
    df_filter = df_filter[df_filter["Platform"] == pilih_platform]
if pilih_kampanye != "Semua":
    df_filter = df_filter[df_filter["Kampanye"] == pilih_kampanye]
df_filter = df_filter[df_filter["CTR (%)"] >= min_ctr]

with st.sidebar:
    st.info(f"Menampilkan **{len(df_filter)}** dari **{len(df)}** baris data.")

# ==========================================
# 6. HEADER
# ==========================================
st.markdown('<div class="main-title">📊 Dashboard <span>Workflow Digital Marketing</span> UMKM</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Pantau performa iklan, kelola data kampanye, dan dapatkan saran strategi secara otomatis.</div>', unsafe_allow_html=True)

# ==========================================
# 7. KARTU KPI
# ==========================================
st.markdown("### 📌 Ringkasan Performa")
kpi_cols = st.columns(4)
kpi_items = [
    ("Total Konversi", f"{int(df_filter['Konversi'].sum()) if not df_filter.empty else 0}", "#dbeafe", "#1d4ed8"),
    ("Total Pengeluaran", f"Rp {df_filter['Pengeluaran'].sum():,.0f}" if not df_filter.empty else "Rp 0", "#ede9fe", "#6d28d9"),
    ("Rata-rata CTR", f"{df_filter['CTR (%)'].mean():.2f}%" if not df_filter.empty else "0%", "#dcfce7", "#15803d"),
    ("Rata-rata CPA", f"Rp {df_filter['CPA (Rp)'].mean():,.0f}" if not df_filter.empty else "Rp 0", "#fef3c7", "#b45309"),
]
for col, (label, value, bg, fg) in zip(kpi_cols, kpi_items):
    with col:
        st.markdown(f"""
        <div class="kpi-card" style="background: {bg}; color: #000000; border-left-color: #000000;">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================
# 8. TAB NAVIGASI
# ==========================================
tab1, tab2, tab3, tab4 = st.tabs(["📈 Grafik Analitik", "✏️ Kelola Data", "📋 Workflow & Status", "💡 Evaluasi & Saran"])

with tab1:
    if not df_filter.empty:
        st.markdown('<div class="group-box" style="background:#ffffff; border-left:6px solid #3b82f6;">', unsafe_allow_html=True)
        st.markdown('<div class="group-title">📊 Performa Kampanye & Platform</div>', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            fig_bar = px.bar(df_filter, x="Kampanye", y=["Klik", "Konversi"],
                             barmode="group", color_discrete_sequence=["#3b82f6", "#8b5cf6"])
            fig_bar.update_layout(paper_bgcolor="white", plot_bgcolor="white",
                                  legend_title="Metrik", margin=dict(t=20, b=20, l=10, r=10), height=320,
                                  font=dict(color="#000000"))
            st.plotly_chart(fig_bar, use_container_width=True)
        with c2:
            fig_pie = px.pie(df_filter, names="Platform", values="Pengeluaran", hole=0.45,
                             color_discrete_sequence=["#3b82f6", "#8b5cf6", "#ec4899", "#10b981", "#f59e0b"])
            fig_pie.update_layout(paper_bgcolor="white", plot_bgcolor="white",
                                  margin=dict(t=20, b=20, l=10, r=10), height=320,
                                  font=dict(color="#000000"))
            st.plotly_chart(fig_pie, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="group-box" style="background:#ffffff; border-left:6px solid #8b5cf6;">', unsafe_allow_html=True)
        st.markdown('<div class="group-title">📈 Tren Konversi Harian</div>', unsafe_allow_html=True)
        df_sorted = df_filter.sort_values("Tanggal")
        fig_line = go.Figure()
        fig_line.add_trace(go.Scatter(
            x=df_sorted["Tanggal"], y=df_sorted["Konversi"], mode="lines+markers",
            line=dict(color="#8b5cf6", width=3), marker=dict(size=9, color="#3b82f6"),
            fill="tozeroy", fillcolor="rgba(139, 92, 246, 0.12)"))
        fig_line.update_layout(paper_bgcolor="white", plot_bgcolor="white",
                               xaxis_title="Tanggal", yaxis_title="Konversi",
                               margin=dict(t=20, b=20, l=10, r=10), height=320,
                               font=dict(color="#000000"))
        st.plotly_chart(fig_line, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.info("Tidak ada data yang cocok dengan filter.")

with tab2:
    st.markdown('<div class="group-box" style="background:#ffffff; border-left:6px solid #10b981;">', unsafe_allow_html=True)
    st.markdown('<div class="group-title">✏️ Kelola Data Kampanye</div>', unsafe_allow_html=True)
    st.caption("Ubah angka/teks di sel, centang baris lalu tekan Delete untuk menghapus, atau tambah baris baru lewat tombol '+' di bawah.")
    edited_df = st.data_editor(
        df[["Tanggal", "Kampanye", "Platform", "Pengeluaran", "Tayangan", "Klik", "Konversi"]],
        num_rows="dynamic", use_container_width=True, key="editor_kampanye")
    b1, b2, b3 = st.columns([1, 1, 3])
    with b1:
        if st.button("💾 Simpan Perubahan"):
            edited_df.to_csv(CSV_FILE, index=False)
            st.success("Perubahan tersimpan!")
            st.rerun()
    with b2:
        if st.button("🔄 Reset Data"):
            pd.DataFrame(default_data).to_csv(CSV_FILE, index=False)
            st.warning("Data dikembalikan ke awal.")
            st.rerun()
    with b3:
        if not edited_df.equals(df[edited_df.columns]):
            edited_df.to_csv(CSV_FILE, index=False)
            st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

with tab3:
    st.markdown('<div class="group-box" style="background:#ffffff; border-left:6px solid #f59e0b;">', unsafe_allow_html=True)
    st.markdown('<div class="group-title">📋 Status Workflow & Rekomendasi Tindakan</div>', unsafe_allow_html=True)
    if not df_filter.empty:
        st.dataframe(df_filter[["Kampanye", "Platform", "CTR (%)", "Konversi", "Status", "Tindakan"]], use_container_width=True)
    else:
        st.info("Tidak ada data untuk ditampilkan.")
    st.markdown('</div>', unsafe_allow_html=True)

with tab4:
    st.markdown('<div class="group-box" style="background:#ffffff; border-left:6px solid #ec4899;">', unsafe_allow_html=True)
    st.markdown('<div class="group-title">💡 Evaluasi Performa & Saran Strategi</div>', unsafe_allow_html=True)
    if not df_filter.empty:
        total_pengeluaran = df_filter["Pengeluaran"].sum()
        total_konversi = df_filter["Konversi"].sum()
        cpa_global = total_pengeluaran / total_konversi if total_konversi > 0 else 0
        ctr_global = df_filter["CTR (%)"].mean()
        best_conv = df_filter.loc[df_filter["Konversi"].idxmax()]
        worst_conv = df_filter.loc[df_filter["Konversi"].idxmin()]
        best_platform = df_filter.groupby("Platform")["Konversi"].sum().idxmax()
        e1, e2, e3 = st.columns(3)
        eval_cards = [
            ("🏆 Kampanye Terbaik", best_conv["Kampanye"], f"{int(best_conv['Konversi'])} konversi", "#fef3c7", "#b45309"),
            ("📱 Platform Terbaik", best_platform, f"{int(df_filter[df_filter['Platform']==best_platform]['Konversi'].sum())} konversi", "#dbeafe", "#1d4ed8"),
            ("💰 CPA Global", f"Rp {cpa_global:,.0f}", "Biaya per konversi", "#ede9fe", "#6d28d9"),
        ]
        for col, (label, value, sub, bg, fg) in zip([e1, e2, e3], eval_cards):
            with col:
                st.markdown(f"""
                <div class="kpi-card" style="background: {bg}; color: #000000; border-left-color: #000000;">
                    <div class="kpi-label">{label}</div>
                    <div class="kpi-value" style="font-size:1.35rem;">{value}</div>
                    <div style="font-size:0.82rem; opacity:0.85; color:#000000; font-weight:700;">{sub}</div>
                </div>
                """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        if ctr_global >= 5:
            st.success(f"✅ Rata-rata CTR **{ctr_global:.2f}%** sudah di atas ambang batas 5%.")
        else:
            st.warning(f"⚠️ Rata-rata CTR **{ctr_global:.2f}%** masih di bawah ambang batas 5%.")
        st.markdown("##### 📌 Rekomendasi Tindakan")
        saran_list = []
        if worst_conv["Konversi"] < best_conv["Konversi"] * 0.5:
            saran_list.append(f"**Optimasi Kampanye '{worst_conv['Kampanye']}'** — konversi terendah ({int(worst_conv['Konversi'])}). Evaluasi target audiens atau ganti materi iklan.")
        saran_list.append(f"**Alokasi Anggaran** — prioritaskan **{best_platform}** karena menyumbang konversi tertinggi.")
        low_ctr = df_filter[df_filter["CTR (%)"] < 5]
        if not low_ctr.empty:
            daftar = ", ".join(low_ctr["Kampanye"].unique())
            saran_list.append(f"**Perbaiki Iklan CTR Rendah (< 5%)** — kampanye: *{daftar}*. Coba ganti headline/visual.")
        if cpa_global > 15000:
            saran_list.append(f"**Efisiensi Biaya (CPA Rp {cpa_global:,.0f})** — cukup tinggi, optimalkan landing page atau lakukan retargeting.")
        else:
            saran_list.append(f"**Biaya Iklan Efisien (CPA Rp {cpa_global:,.0f})** — pertahankan strategi & A/B testing.")
        for s in saran_list:
            st.info(s)
    else:
        st.info("Tidak ada data untuk dievaluasi.")
    st.markdown('</div>', unsafe_allow_html=True)
