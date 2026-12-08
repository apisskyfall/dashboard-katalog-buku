# 📚 Analisis Eksplorasi Data (EDA) & Web Dashboard Katalog Buku

Proyek akhir mata kuliah **Data Analitik**, Program Studi Sarjana Teknologi Informasi, Fakultas Sains dan Teknologi, UIN Ar-Raniry Banda Aceh. Proyek ini menerapkan pengumpulan data otomatis (*web scraping*), pembersihan data, analisis statistik deskriptif, serta visualisasi interaktif berbasis web.

## 👥 Anggota Kelompok & Pembagian Tugas
| No | Nama Mahasiswa | NIM | Pembagian Tugas |
| :--- | :--- | :--- | :--- |
| 1 | Muhammad Al Hafiz | 250705198 | Web Scraping (`scraper.py`), Web Dashboard (`app.py`), & Dokumentasi |
| 2 | [Nama Anggota 2] | [NIM Anggota 2] | Data Cleaning (`clean_data.csv`) & Statistika Deskriptif |
| 3 | [Nama Anggota 3] | [NIM Anggota 3] | Visualisasi Eksploratif (`eda.ipynb`) & Interpretasi Hasil |

## 📂 Sumber Data & Kamus Data
- **Sumber Data:** [Books to Scrape](https://books.toscrape.com/)
- **Metode Pengumpulan:** Web Scraping menggunakan Python (`requests` dan `BeautifulSoup4`) dengan jeda 1 detik antarpermintaan (`time.sleep(1)`).
- **Tanggal Pengambilan Data:** 8 Desember 2026
- **Ukuran Dataset Bersih:** 1.000 baris, 5 kolom (`data/clean_data.csv`)

**Kamus Data (`clean_data.csv`):**
- `judul` *(string)*: Judul lengkap buku yang tercantum pada katalog.
- `kategori` *(string)*: Kategori atau genre buku (total 50 kategori).
- `harga_gbp` *(float)*: Harga buku dalam satuan mata uang Poundsterling (£).
- `rating` *(integer)*: Tingkat penilaian buku dalam skala bintang 1 hingga 5.
- `stok_status` *(string)*: Status ketersediaan stok buku (`In stock`).

## 💡 Pertanyaan EDA & Ringkasan Temuan Utama
1. **Kategori mana yang memiliki rata-rata harga tertinggi?**  
   Kategori seperti *Suspense*, *Novels*, dan *Politics* memiliki rata-rata harga tertinggi dibandingkan rata-rata keseluruhan katalog (£35,07).
2. **Bagaimana sebaran harga buku dan apakah terdapat outlier?**  
   Sebaran harga buku cenderung merata (*uniform*) pada rentang £10,00 hingga £59,99 dengan median sekitar £35,98, dan tidak ditemukan nilai ekstrem (*outlier*) di luar batas bawah/atas IQR.
3. **Apakah rating tinggi selalu sejalan dengan harga buku yang mahal?**  
   Tidak. Nilai korelasi Pearson antara harga dan rating mendekati nol (0,028), sehingga buku berating tinggi tersebar merata di seluruh kelas harga.
4. **Keterbatasan Data:**  
   Dataset bersumber dari katalog statis *Books to Scrape* sehingga hanya menggambarkan kondisi saat pengumpulan data dan tidak merepresentasikan volume penjualan maupun hubungan sebab-akibat.

## 🚀 Cara Menjalankan Program
1. Pastikan Python 3.x sudah terinstal di komputer.
2. Buka folder proyek di terminal, lalu buat dan aktifkan *virtual environment*:
   ```bash
   python -m venv venv
   venv\Scripts\activate