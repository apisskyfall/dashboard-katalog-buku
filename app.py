import pandas as pd
import plotly.express as px
import streamlit as st

# Konfigurasi halaman utama
st.set_page_config(
    page_title="Dashboard Analisis Katalog & Harga Buku",
    page_icon="📚",
    layout="wide",
)


# Fungsi memuat data dengan cache
@st.cache_data
def load_data():
  df = pd.read_csv("data/clean_data.csv")
  return df


try:
  df = load_data()
except FileNotFoundError:
  st.error(
      "File 'data/clean_data.csv' tidak ditemukan. Pastikan Anda sudah"
      " menjalankan notebook EDA dan menyimpan clean_data.csv di folder data/."
  )
  st.stop()

# ==========================================
# 1. HEADER DAN SUMBER DATA (3 Poin)
# ==========================================
st.title("📚 Dashboard Eksplorasi Data: Katalog & Harga Buku")
st.markdown("""
Dashboard interaktif ini menyajikan hasil Exploratory Data Analysis (EDA) terhadap data katalog 1.000 buku 
yang dikumpulkan melalui teknik *web scraping* dari situs **Books to Scrape**.
""")

with st.expander("ℹ️ Informasi Sumber Data & Metodologi", expanded=False):
  st.markdown(f"""
    - **Sumber Data:** [Books to Scrape](https://books.toscrape.com/) *(Web Scraping)*
    - **Tanggal Pengambilan Data:** 8 Desember 2026
    - **Dataset Bersih (`clean_data.csv`):** {len(df):,} baris buku | {len(df.columns)} kolom (`judul`, `kategori`, `harga_gbp`, `rating`, `stok_status`)
    """)

st.divider()

# ==========================================
# 2. FILTER DINAMIS DI SIDEBAR (6 Poin)
# ==========================================
st.sidebar.header("🔍 Filter Eksplorasi Data")

# Filter 1: Kategori Buku (Multiselect)
semua_kategori = sorted(df["kategori"].dropna().unique().tolist())
selected_kategori = st.sidebar.multiselect(
    "Pilih Kategori Buku:",
    options=semua_kategori,
    default=semua_kategori,
    help="Pilih satu atau beberapa kategori buku untuk memfilter grafik.",
)

# Filter 2: Rentang Harga GBP (Slider)
min_harga = float(df["harga_gbp"].min())
max_harga = float(df["harga_gbp"].max())
selected_harga = st.sidebar.slider(
    "Rentang Harga Buku (£ GBP):",
    min_value=min_harga,
    max_value=max_harga,
    value=(min_harga, max_harga),
)

# Filter 3: Rating Bintang (Multiselect)
semua_rating = sorted(df["rating"].dropna().unique().tolist())
selected_rating = st.sidebar.multiselect(
    "Pilih Rating Bintang (1–5):",
    options=semua_rating,
    default=semua_rating,
)

# Filter 4: Pencarian Judul Buku (Text Input)
search_judul = st.sidebar.text_input(
    "Cari Judul Buku:", placeholder="Ketik kata kunci judul..."
)

# Terapkan semua filter ke DataFrame
df_filtered = df[
    (df["kategori"].isin(selected_kategori))
    & (df["harga_gbp"] >= selected_harga[0])
    & (df["harga_gbp"] <= selected_harga[1])
    & (df["rating"].isin(selected_rating))
]

if search_judul:
  df_filtered = df_filtered[
      df_filtered["judul"].str.contains(search_judul, case=False, na=False)
  ]

# Peringatan jika hasil filter kosong
if df_filtered.empty:
  st.warning(
      "Tidak ada buku yang sesuai dengan kombinasi filter saat ini. Silakan"
      " ubah pengaturan filter di sidebar."
  )
  st.stop()

# ==========================================
# 3. KARTU KPI DINAMIS (5 Poin)
# ==========================================
st.subheader("📌 Ringkasan Statistik Utama (KPI)")
kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
  st.metric(
      label="Total Buku Terpilih",
      value=f"{len(df_filtered):,} buku",
      delta=f"{len(df_filtered) - len(df):,} dari total katalog",
  )

with kpi2:
  avg_harga = df_filtered["harga_gbp"].mean()
  overall_avg = df["harga_gbp"].mean()
  st.metric(
      label="Rata-Rata Harga",
      value=f"£{avg_harga:,.2f}",
      delta=f"{avg_harga - overall_avg:+.2f} vs keseluruhan",
  )

with kpi3:
  median_harga = df_filtered["harga_gbp"].median()
  st.metric(label="Median Harga", value=f"£{median_harga:,.2f}")

with kpi4:
  avg_rating = df_filtered["rating"].mean()
  st.metric(label="Rata-Rata Rating", value=f"{avg_rating:.2f} / 5.0 ⭐")

st.divider()

# ==========================================
# 4. GRAFIK INTERAKTIF EDA (7 Poin)
# ==========================================
st.subheader("📈 Visualisasi Hasil Analisis Data (EDA)")

row1_col1, row1_col2 = st.columns(2)

with row1_col1:
  # Grafik 1: Top 10 Kategori dengan Rata-Rata Harga Tertinggi
  avg_kategori = (
      df_filtered.groupby("kategori", as_index=False)["harga_gbp"]
      .mean()
      .sort_values(by="harga_gbp", ascending=False)
      .head(10)
  )
  fig_bar = px.bar(
      avg_kategori,
      x="harga_gbp",
      y="kategori",
      orientation="h",
      title="1. Top 10 Kategori dengan Rata-Rata Harga Tertinggi",
      labels={"harga_gbp": "Rata-Rata Harga (£)", "kategori": "Kategori Buku"},
      color="harga_gbp",
      color_continuous_scale="Blues",
  )
  fig_bar.update_layout(yaxis={"categoryorder": "total ascending"})
  st.plotly_chart(fig_bar, use_container_width=True)

with row1_col2:
  # Grafik 2: Distribusi Sebaran Harga & Boxplot Outlier
  fig_hist = px.histogram(
      df_filtered,
      x="harga_gbp",
      nbins=25,
      marginal="box",
      title="2. Distribusi Harga Buku & Deteksi Outlier",
      labels={"harga_gbp": "Harga Buku (£)"},
      color_discrete_sequence=["#2E86C1"],
  )
  st.plotly_chart(fig_hist, use_container_width=True)

row2_col1, row2_col2 = st.columns(2)

with row2_col1:
  # Grafik 3: Sebaran Harga Berdasarkan Rating Bintang (Boxplot)
  fig_box_rating = px.box(
      df_filtered,
      x="rating",
      y="harga_gbp",
      color="rating",
      title="3. Hubungan & Sebaran Harga Berdasarkan Rating",
      labels={"rating": "Rating Bintang (1–5)", "harga_gbp": "Harga Buku (£)"},
      points="outliers",
  )
  st.plotly_chart(fig_box_rating, use_container_width=True)

with row2_col2:
  # Grafik 4: Heatmap Jumlah Buku per Kategori (Top 10) & Rating
  top10_kat_names = df_filtered["kategori"].value_counts().head(10).index
  df_top10 = df_filtered[df_filtered["kategori"].isin(top10_kat_names)]
  crosstab_data = pd.crosstab(df_top10["kategori"], df_top10["rating"])

  fig_heat = px.imshow(
      crosstab_data,
      text_auto=True,
      aspect="auto",
      color_continuous_scale="YlGnBu",
      title="4. Jumlah Buku pada Top 10 Kategori Berdasarkan Rating",
      labels=dict(x="Rating Bintang", y="Kategori Buku", color="Jumlah Buku"),
  )
  st.plotly_chart(fig_heat, use_container_width=True)

st.divider()

# ==========================================
# 5. TABEL DATA & RINGKASAN TEMUAN (4 Poin)
# ==========================================
tab_temuan, tab_data = st.tabs(
    ["💡 Ringkasan Temuan Utama", "📋 Tabel Data Terfilter"]
)

with tab_temuan:
  st.subheader("Ringkasan Temuan Utama Analisis")
  st.markdown("""
    1. **Variasi Harga Antar Kategori:** Kategori seperti *Suspense*, *Novels*, dan *Politics* menempati jajaran teratas dengan rata-rata harga tertinggi di atas rata-rata keseluruhan katalog (~£35.07).
    2. **Distribusi Harga Merata (Uniform):** Berdasarkan histogram dan perhitungan IQR, harga buku tersebar cukup merata dari kisaran £10.00 hingga £59.99 tanpa adanya pencilan ekstrem (*outlier* di luar batas IQR).
    3. **Hubungan Harga dan Rating:** Nilai korelasi antara `harga_gbp` dan `rating` mendekati nol (~0.028), yang membuktikan bahwa buku dengan rating bintang 5 tidak selalu memiliki harga yang lebih mahal dibandingkan buku bintang 1.
    4. **Keterbatasan Data:** Data berasal dari situs simulasi katalog (*Books to Scrape*) dan hanya merekam harga serta rating statis pada saat *scraping* dilakukan, sehingga korelasi variabel tidak menunjukkan hubungan sebab-akibat maupun tren penjualan riil.
    """)

with tab_data:
  st.subheader(f"Daftar Buku Terfilter ({len(df_filtered):,} baris)")
  st.dataframe(df_filtered, use_container_width=True, height=400)

  csv_bytes = df_filtered.to_csv(index=False).encode("utf-8-sig")
  st.download_button(
      label="⬇️ Unduh Data Terfilter (CSV)",
      data=csv_bytes,
      file_name="books_filtered.csv",
      mime="text/csv",
  )