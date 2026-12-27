# 📊 LINKEDIN JOB MARKET ANALYTICS
### Analisis Big Data terhadap Tren Lowongan Pekerjaan, Permintaan Keterampilan, dan Karakteristik Pasar Kerja

<p align="center">
  **BIG DATA ANALYTICS – TUGAS 2**
</p>

---

## 🌐 Akses Dashboard

**Dashboard Interaktif Streamlit**

🔗 **https://tugas2-abd-2026-hybjuknfmhafj8zyx4lsqn.streamlit.app/**

**Repository GitHub:**

https://github.com/UMM-GURU/tugas2-abd-2026

---

## 1. Deskripsi Proyek

Perkembangan teknologi digital telah mendorong perubahan dalam proses perekrutan tenaga kerja. Platform pencarian kerja seperti LinkedIn menghasilkan data dalam jumlah besar yang memuat informasi mengenai lowongan pekerjaan, perusahaan, lokasi pekerjaan, serta keterampilan yang dibutuhkan oleh industri.

Proyek **LinkedIn Job Market Analytics** dikembangkan untuk mengolah dan menganalisis data lowongan pekerjaan berskala besar menggunakan pendekatan Big Data Analytics. Penelitian ini berfokus pada identifikasi tren pasar kerja, keterampilan yang paling banyak dibutuhkan, perusahaan dengan aktivitas perekrutan tertinggi, serta karakteristik pekerjaan berdasarkan lokasi, jenis pekerjaan, dan tingkat jabatan.

Pengolahan data dilakukan menggunakan Polars untuk preprocessing, DuckDB untuk pemrosesan kueri analitis, serta Streamlit dan Plotly untuk membangun dashboard interaktif.

Hasil pengolahan disajikan dalam bentuk visualisasi dan informasi statistik sehingga pengguna dapat mengeksplorasi karakteristik pasar kerja berdasarkan berbagai kriteria.

## 2. Tujuan Proyek

Proyek ini memiliki beberapa tujuan utama:

1. Mengolah dataset lowongan pekerjaan dalam skala besar secara efisien.
2. Mengidentifikasi keterampilan yang paling banyak diminta oleh perusahaan.
3. Menganalisis perusahaan dengan jumlah lowongan pekerjaan tertinggi.
4. Mengetahui distribusi lowongan pekerjaan berdasarkan negara.
5. Menganalisis karakteristik pekerjaan berdasarkan jenis dan tingkat jabatan.
6. Mengembangkan dashboard interaktif sebagai media eksplorasi dan penyajian hasil analisis Big Data.

## 3. Informasi Dataset

Dataset yang digunakan dalam proyek ini adalah **LinkedIn Job Postings Dataset**.

Periode observasi data berlangsung pada 12 Januari 2024 sampai dengan 17 Januari 2024.

### Statistik Dataset

| Komponen | Jumlah |
|---|---:|
| Total Lowongan Pekerjaan | 1.348.454 |
| Total Perusahaan | 90.495 |
| Negara | 4 |
| Unique Skill Strings | 2.773.202 |
| Total Asosiasi Keterampilan | 26.780.492 |
| Lowongan Memiliki Keterampilan | 1.294.374 |
| Lowongan Tanpa Keterampilan | 54.080 |

### Cakupan Wilayah

Dataset mencakup empat negara:

- United States
- United Kingdom
- Canada
- Australia

### Komponen Dataset

**A. Job Postings**

Memuat informasi mengenai:
- Identitas lowongan pekerjaan.
- Nama perusahaan.
- Judul pekerjaan.
- Negara pencarian.
- Jenis pekerjaan.
- Tingkat jabatan.
- Tanggal pertama kali terdeteksi.
- Tautan lowongan pekerjaan.

**B. Job Skills**

Memuat informasi keterampilan yang berhubungan dengan masing-masing lowongan pekerjaan, termasuk identitas lowongan dan nama keterampilan yang telah dinormalisasi.

## 4. Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| Polars | Pemrosesan dan pembersihan data berskala besar |
| DuckDB | Pemrosesan kueri analitis menggunakan SQL |
| Parquet | Penyimpanan data dalam format kolumnar |
| Streamlit | Pengembangan dashboard interaktif |
| Plotly | Pembuatan visualisasi data |
| Pandas | Pengolahan hasil kueri dan analisis data |
| Git & GitHub | Pengelolaan kode dan kolaborasi proyek |

## 5. Metodologi Pengolahan Data

Proses pengerjaan proyek terdiri atas beberapa tahapan.

### 5.1 Data Preprocessing

Tahap preprocessing dilakukan menggunakan Polars untuk membersihkan dan mempersiapkan dataset sebelum proses analisis.

Tahapan yang dilakukan meliputi:
- Pemeriksaan struktur dan tipe data.
- Pembersihan data.
- Normalisasi atribut tertentu.
- Validasi tanggal dan datetime.
- Pemeriksaan nilai kosong.
- Pemeriksaan duplikasi identitas lowongan.
- Validasi hubungan antara data lowongan pekerjaan dan keterampilan.

### 5.2 Validasi Data

Validasi dilakukan untuk memastikan konsistensi data setelah proses preprocessing.

Hasil validasi menunjukkan:
- Total lowongan pekerjaan sebanyak 1.348.454.
- Seluruh identitas `job_link` bersifat unik.
- Tidak ditemukan duplikasi `job_link` pada dataset hasil preprocessing.
- Total asosiasi keterampilan sebanyak 26.780.492.
- Tidak ditemukan asosiasi keterampilan tanpa pasangan lowongan pekerjaan.

### 5.3 Penyimpanan Data

Dataset yang telah dibersihkan disimpan menggunakan format Parquet, yaitu:

- `linkedin_job_postings_cleaned.parquet`
- `job_skills_cleaned.parquet`

Format Parquet digunakan untuk mendukung penyimpanan dan pembacaan data secara efisien.

### 5.4 Analisis Data

DuckDB digunakan untuk menjalankan kueri analitis terhadap dataset yang telah diproses.

Analisis meliputi perhitungan KPI, distribusi lowongan, permintaan keterampilan, aktivitas perekrutan perusahaan, serta karakteristik pekerjaan.

### 5.5 Visualisasi dan Dashboard

Hasil analisis kemudian disajikan menggunakan Streamlit dan Plotly dalam bentuk dashboard interaktif yang memungkinkan pengguna melakukan eksplorasi berdasarkan filter yang tersedia.

## 6. Arsitektur Sistem

Alur pengolahan dan analisis data dalam proyek ini dapat digambarkan sebagai berikut:

```text
       LINKEDIN JOB POSTINGS DATASET
                    |
                    v
            DATA PREPROCESSING
                  POLARS
                    |
                    v
             DATA VALIDATION
                    |
                    v
             PARQUET STORAGE
                    |
          +---------+---------+
          |                   |
          v                   v
     JOB POSTINGS         JOB SKILLS
          |                   |
          +---------+---------+
                    |
                    v
               DUCKDB
             QUERY ENGINE
                    |
                    v
            ANALYTICAL QUERY
                    |
                    v
           STREAMLIT + PLOTLY
                    |
                    v
          INTERACTIVE DASHBOARD
                    |
                    v
             DATA INSIGHTS
```

## 7. Fitur Dashboard

Dashboard LinkedIn Job Market Analytics menyediakan empat bagian analisis utama.

### 7.1 Market Overview

Menyajikan gambaran umum pasar kerja berdasarkan:
- Total lowongan pekerjaan.
- Total perusahaan.
- Jumlah negara.
- Jumlah keterampilan unik.
- Distribusi lowongan berdasarkan negara.
- Distribusi jenis pekerjaan.

### 7.2 Skills Analysis

Menganalisis keterampilan yang paling banyak dibutuhkan oleh perusahaan.

Fitur yang tersedia:
- Peringkat keterampilan berdasarkan jumlah lowongan.
- Top demanded skills.
- Jumlah lowongan untuk setiap keterampilan.
- Persentase permintaan keterampilan.

### 7.3 Company Analysis

Menganalisis aktivitas perekrutan perusahaan berdasarkan jumlah lowongan yang tersedia.

Fitur yang tersedia:
- Top recruiting companies.
- Peringkat perusahaan berdasarkan jumlah lowongan.
- Perbandingan aktivitas perekrutan perusahaan.

### 7.4 Job Characteristics

Menganalisis karakteristik pekerjaan berdasarkan posisi dan kategori pekerjaan.

Fitur yang tersedia:
- Top job positions.
- Distribusi jenis pekerjaan.
- Distribusi tingkat jabatan.
- Karakteristik lowongan pekerjaan.

### 7.5 Interactive Filters

Dashboard dilengkapi dengan beberapa filter interaktif:

- Country.
- Job Type.
- Job Level.
- First Seen Period.

Filter tersebut memungkinkan pengguna mengeksplorasi hasil analisis berdasarkan kriteria yang dipilih.

## 8. Hasil Analisis Awal

Berdasarkan hasil pengolahan dataset tanpa penerapan filter, diperoleh beberapa temuan awal.

### 8.1 Keterampilan Paling Dibutuhkan

| Keterampilan | Jumlah Lowongan |
|---|---:|
| Communication | 365.931 |
| Customer Service | 276.470 |
| Teamwork | 226.014 |
| Communication Skills | 195.065 |
| Leadership | 183.681 |
| Problem Solving | 146.018 |
| Time Management | 142.010 |
| Attention to Detail | 132.669 |
| Problemsolving | 127.040 |
| Project Management | 120.052 |

Keterampilan Communication menempati posisi tertinggi berdasarkan jumlah lowongan yang mencantumkannya. Hal ini menunjukkan bahwa kemampuan komunikasi memiliki frekuensi permintaan yang tinggi dalam dataset yang dianalisis.

### 8.2 Distribusi Jenis Pekerjaan

| Jenis Pekerjaan | Jumlah Lowongan |
|---|---:|
| Onsite | 1.337.633 |
| Hybrid | 6.562 |
| Remote | 4.259 |

Hasil tersebut menunjukkan bahwa lowongan dengan sistem kerja Onsite mendominasi dataset dibandingkan dengan kategori Hybrid dan Remote.

### 8.3 Perusahaan dengan Lowongan Terbanyak

| Perusahaan | Jumlah Lowongan |
|---|---:|
| Health eCareers | 41.598 |
| Jobs for Humanity | 27.680 |
| TravelNurseSource | 16.142 |
| Dollar General | 14.815 |
| PracticeLink | 9.738 |

Hasil ini memberikan gambaran mengenai perusahaan yang memiliki aktivitas perekrutan paling tinggi dalam dataset.

## 9. Struktur Proyek

```text
tugas2-abd-2026/
│
├── app.py
│
├── src/
│   ├── __init__.py
│   ├── preprocessing.py
│   └── queries.py
│
├── data/
│   └── processed/
│       ├── linkedin_job_postings_cleaned.parquet
│       └── job_skills_cleaned.parquet
│
├── .streamlit/
│   └── config.toml
│
├── requirements.txt
│
├── notebooks/
│   └── analisis_bigdata.ipynb
│
└── README.md
```

**Catatan:** File dataset Parquet berukuran besar dapat disediakan melalui GitHub Releases dan tidak harus dimasukkan langsung ke dalam repository utama.

## 10. Instalasi dan Menjalankan Aplikasi

### Persyaratan

- Python versi 3.10 atau lebih baru.
- Git.
- pip.
- Seluruh dependensi yang tercantum dalam `requirements.txt`.
- Dataset Parquet yang telah diproses.

### A. Clone Repository

```bash
git clone https://github.com/UMM-GURU/tugas2-abd-2026.git
```

### B. Masuk ke Direktori Proyek

```bash
cd tugas2-abd-2026
```

### C. Instalasi Dependensi

```bash
pip install -r requirements.txt
```

### D. Menjalankan Dashboard

```bash
streamlit run app.py
```

Setelah berhasil dijalankan, dashboard dapat diakses melalui alamat lokal yang diberikan oleh Streamlit.

## 11. Deployment Aplikasi

Aplikasi dikembangkan menggunakan Streamlit dan dipublikasikan melalui Streamlit Community Cloud.

**Link Dashboard Publik:**

> **https://tugas2-abd-2026-hybjuknfmhafj8zyx4lsqn.streamlit.app/**

Melalui dashboard tersebut, pengguna dapat mengakses visualisasi dan hasil analisis tanpa perlu menjalankan kode program secara langsung di komputer masing-masing.

## 12. Keterbatasan Analisis

Beberapa hal perlu diperhatikan dalam menginterpretasikan hasil analisis:

1. Periode observasi dataset hanya mencakup tanggal 12–17 Januari 2024.
2. Dataset merupakan kumpulan lowongan pekerjaan dari LinkedIn, sehingga tidak merepresentasikan keseluruhan pasar tenaga kerja.
3. Terdapat variasi penulisan keterampilan yang berpotensi memengaruhi pengelompokan hasil analisis.
4. Jumlah lowongan pekerjaan tidak selalu menunjukkan jumlah posisi unik yang tersedia di seluruh pasar kerja.
5. Hasil analisis bersifat deskriptif dan tidak secara langsung menunjukkan hubungan sebab-akibat.

## 13. Anggota Kelompok

| No | Nama Lengkap | NIM | Akun GitHub | Kontribusi |
|:--:|--------------|-----|-------------|------------|
| 1 | M. Raihan Abdi | 202310370311474 | [reyboy11](https://github.com/reyboy11) | Preprocessing data, pengembangan query, dashboard, dan deployment |
| 2 | Adriansyah Pratama | 202310370311481 | [Raidertekno](https://github.com/Raidertekno) | Eksplorasi data, visualisasi, dan interpretasi hasil analisis |
| 3 | Zaky Fauzan A | 202310370311470 | [zakyyfauzan](https://github.com/zakyyfauzan) | Dokumentasi proyek dan pendukung analisis |


## Tautan Produk Data

- **Live Dashboard (Streamlit Community Cloud):** `https://tugas2-abd-2026-hybjuknfmhafj8zyx4lsqn.streamlit.app/`
- **Dataset Olahan (HuggingFace Datasets):** `https://tugas2-abd-2026-hybjuknfmhafj8zyx4lsqn.streamlit.app/`
- **Video Presentasi (3–4 Menit):** `https://drive.google.com/drive/folders/1hnP-n4P-W4SSu5nPXCfmL1HWuCtF8YPL?usp=sharing`
  
## 14. Penutup

Proyek LinkedIn Job Market Analytics menunjukkan penerapan teknologi Big Data dalam pengolahan dan analisis data lowongan pekerjaan berskala besar.

Melalui kombinasi Polars, Parquet, DuckDB, Streamlit, dan Plotly, data yang berjumlah jutaan baris dapat diolah menjadi informasi yang lebih mudah dipahami dan dieksplorasi.

Hasil analisis diharapkan dapat memberikan gambaran mengenai tren perekrutan, keterampilan yang banyak dibutuhkan, serta karakteristik pasar kerja berdasarkan dataset yang digunakan.

---

<p align="center">
  **LINKEDIN JOB MARKET ANALYTICS**
  
  *Mengolah Data Berskala Besar Menjadi Informasi Pasar Kerja yang Bermakna.*
  
  **Big Data Analytics – Project 2**
</p>
