<div align="center">

# MOVE
### Mobility Optimization & Visual Explorer

**Beyond the Ride: Uncovering Hidden Imbalances in Urban Mobility**

Enterprise Analytics · Divvy Bike-Sharing · Chicago · 2025

[![Live Dashboard](https://img.shields.io/badge/Live_Dashboard-Streamlit-267C89?style=for-the-badge)](https://move-beyond-the-ride.streamlit.app/)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tapaicelok/uas-2802467911-MOVE/blob/main/notebook/2802467911_analysis.ipynb)

[Analysis Notebook](notebook/2802467911_analysis.ipynb) · [Data Pipeline](pipeline/data_pipeline.png) · [Live Dashboard](https://move-beyond-the-ride.streamlit.app/)

</div>

---

## 1. Student Information

| Information | Details |
| --- | --- |
| Name | Dominique Gabriella Hermansyah |
| NIM | 2802467911 |
| Class | LA18 |
| Course | Enterprise Analytics (ISYS6933003) |
| Lecturer | Richard Wiputra |
| Assessment | UAS — Individual Take-Home Project |

## 2. Business Case & Project Summary

MOVE (Mobility Optimization & Visual Explorer) merupakan project Enterprise Analytics yang bertujuan mendukung pengambilan keputusan operasional Divvy Bike-Sharing di Chicago. Tingginya aktivitas perjalanan tidak selalu mencerminkan keseimbangan arus sepeda pada setiap lokasi. Dengan menggunakan data perjalanan periode Januari–Desember 2025, project ini mengintegrasikan descriptive, predictive, dan prescriptive analytics untuk memahami pola mobilitas, mengidentifikasi ketidakseimbangan arus sepeda, memprediksi arrivals dan departures satu jam berikutnya, serta menyimulasikan strategi redistribusi. Hasil analisis disajikan melalui dashboard interaktif Streamlit sebagai alat bantu bagi Operations Manager dalam menentukan prioritas pemantauan stasiun dan mempertimbangkan tindakan operasional berdasarkan data.

| Business Context | Description |
| --- | --- |
| Organization | Divvy Bike-Sharing |
| Industry | Transportation & Mobility |
| Stakeholder | Operations Manager |
| Business problem | Ketidakseimbangan arus sepeda masuk dan keluar antarlokasi dan antarperiode waktu. |
| Decision focus | Station monitoring, bike availability assessment, and redistribution strategy. |

## 3. Dataset & Data Sources

| Attribute | Description |
| --- | --- |
| Primary dataset | Divvy Bike-Sharing Trip Data |
| Location | Chicago, United States |
| Observation period | January–December 2025 |
| Raw files | 12 monthly ZIP archives containing CSV data |
| Raw records | 5,552,994 |
| Original attributes | 13 |
| Additional spatial data | Chicago community area boundaries (77 areas; GeoJSON) |

**Official sources and licenses**

- Divvy Trip Data: https://divvy-tripdata.s3.amazonaws.com/index.html
- Divvy Data License Agreement: https://divvybikes.com/data-license-agreement
- Chicago Community Areas: https://data.cityofchicago.org/Facilities-Geographic-Boundaries/Boundaries-Community-Areas/igwz-8jzy (subject to the Chicago Data Portal's applicable terms of use).

Data digunakan untuk penelitian akademik nonkomersial. Data mentah disertakan berdasarkan izin publikasi yang diperoleh penulis dari pihak Divvy; penggunaan kembali tetap tunduk pada ketentuan lisensi dan ruang lingkup izin tersebut. Data geografis tunduk pada ketentuan sumbernya masing-masing.

Atribut utama meliputi identitas perjalanan, tipe sepeda, waktu mulai dan selesai, nama dan ID stasiun asal dan tujuan, koordinat geografis, serta kategori member/casual. Data batas wilayah digunakan untuk analisis spasial berdasarkan lokasi perjalanan.

## 4. Key Questions

### Descriptive Analytics — What Happened?

- **D1.** Bagaimana pola penggunaan sepeda berdasarkan waktu, lokasi, dan tipe pengguna?
- **D2.** Lokasi mana yang memiliki perbedaan arus sepeda masuk dan keluar yang tinggi?
- **D3.** Bagaimana perbedaan arus sepeda pada jam sibuk pagi dan sore?

### Predictive Analytics — What Will Happen?

- **P1.** Seberapa baik Random Forest memprediksi jumlah sepeda masuk dan keluar pada satu jam berikutnya dibandingkan Seasonal Naive?
- **P2.** Faktor apa saja yang paling berperan dalam hasil prediksi?

### Prescriptive Analytics — What Should We Do?

- **R1.** Lokasi mana yang perlu diprioritaskan untuk pemeriksaan dan pemindahan sepeda?
- **R2.** Bagaimana jumlah sepeda yang dapat dipindahkan memengaruhi hasil simulasi?
- **R3.** Strategi apa yang sesuai untuk setiap kelompok stasiun?

## 5. Data Pipeline Architecture

![MOVE Data Pipeline Architecture](pipeline/data_pipeline.png)

MOVE menggunakan Medallion Architecture dengan pendekatan batch processing.

| Stage | Process | Tools / Output |
| --- | --- | --- |
| Data Source | Mengumpulkan data perjalanan bulanan dan batas wilayah Chicago. | Divvy, Chicago Data Portal |
| Data Ingestion | Memeriksa ketersediaan dan mengunduh dataset yang belum tersedia. | Python, requests, Google Colab |
| Bronze Layer | Menyimpan data mentah. | ZIP, CSV, GeoJSON |
| Data Preprocessing | Profiling, cleaning, validasi, standardisasi, dan harmonisasi ID stasiun. | pandas, NumPy |
| Silver Layer | Menyimpan data yang telah diproses. | Parquet |
| Feature Engineering & Gold Layer | Membentuk fitur temporal, spasial, station flow, dan dataset analitis. | pandas, NumPy, GeoPandas, CSV, Parquet |
| Analytics & Modeling | Analisis deskriptif, prediksi, evaluasi model, dan simulasi redistribusi. | Python, scikit-learn, Plotly |
| Dashboard Data Preparation | Memilih dan mengekspor hasil analisis yang diperlukan dashboard. | CSV, Parquet, GeoJSON |
| Dashboard Deployment | Menyimpan kode dan data dashboard di GitHub, kemudian menyajikannya melalui Streamlit. | GitHub, Streamlit, Plotly |

**Storage architecture:** Notebook menghasilkan folder `01_Bronze_Raw`, `02_Silver_Processed`, dan `03_Gold_Analytics` pada penyimpanan yang dipilih (Google Drive atau local runtime). Repository menggunakan `data/raw/`, `data/processed/silver/`, dan `data/processed/gold/` untuk mendokumentasikan lapisan tersebut.

**Proposed refresh plan:** Pada implementasi operasional, data dapat diperbarui melalui monthly batch refresh, dilanjutkan dengan validasi, pemrosesan, evaluasi model, retraining jika diperlukan, dan publikasi ulang data dashboard. Project ini menggunakan data historis 2025; refresh bulanan terjadwal belum diimplementasikan.

## 6. Analytics Methodology & Selected Findings

### Descriptive Analytics

- Analisis tren temporal, wilayah asal dan tujuan, serta karakteristik member dan casual rider.
- Popularity Paradox melalui Quadrant Analysis untuk membandingkan tingkat aktivitas dan ketidakseimbangan arus stasiun.
- Rush Hour Reversal untuk mengidentifikasi perubahan arah net flow antara jam sibuk pagi dan sore.

**Finding:** Agustus mencatat 790.317 perjalanan, member mencakup 63,99% perjalanan, dan 489 Station ID masuk kelompok Hidden Imbalance, sedangkan 86 masuk kelompok Critical Pressure.

**Business implication:** Prioritas pemantauan sebaiknya mempertimbangkan ketidakseimbangan arus dan pola waktu, bukan hanya popularitas lokasi.

### Predictive Analytics

- Target: jumlah arrivals dan departures satu jam berikutnya pada 200 Station ID terpilih.
- Baseline: Seasonal Naive.
- Model: dua Random Forest Regression terpisah dengan fitur temporal dan aktivitas historis.
- Evaluasi menggunakan pemisahan data berbasis waktu dan metrik regresi.

| Test MAE | Seasonal Naive | Random Forest |
| --- | ---: | ---: |
| Arrivals | 0.8209 | 0.6432 |
| Departures | 0.8444 | 0.6408 |
| Net flow | 1.0144 | 0.6886 |

**Business implication:** Prediksi dapat mendukung pemantauan proaktif pada satu jam berikutnya, tetapi keterbatasan prediksi net flow mengharuskan operator melakukan verifikasi kondisi aktual.

### Prescriptive Analytics

- Mengidentifikasi potential surplus dan potential deficit berdasarkan prediksi net flow.
- Menggunakan Greedy Redistribution untuk memilih pasangan lokasi dan menyimulasikan transfer sepeda dengan batas jumlah sepeda dan asumsi jarak garis lurus 0,05–3 km.
- Mengevaluasi simulasi menggunakan data historis dan menyusun strategi berdasarkan kelompok stasiun.

**Finding:** Dalam satu contoh simulasi, pemindahan 7 sepeda menghasilkan potensi pengurangan imbalance sebesar 57,95%. Evaluasi historis menunjukkan perbaikan pada 39 dari 48 periode jam yang dievaluasi.

**Business implication:** Operator dapat mempertimbangkan redistribusi secara selektif berdasarkan potensi manfaat, dengan verifikasi stok dan kapasitas aktual sebelum bertindak. Hasil tersebut merupakan simulasi, bukan pengurangan imbalance yang telah dicapai dalam operasi nyata.

## 7. Interactive Dashboard

**Public dashboard:** [Launch MOVE Dashboard](https://move-beyond-the-ride.streamlit.app/)

| Page | Analytical Focus | Purpose |
| --- | --- | --- |
| Overview | Descriptive Analytics | Memahami volume, tren, pola geografis, dan karakteristik pengguna. |
| Mobility Intelligence | Descriptive & Predictive Analytics | Mengidentifikasi ketidakseimbangan, pola rush hour, dan mengevaluasi prediksi. |
| Solution Mapping | Prescriptive Analytics | Menampilkan rekomendasi strategi, potensi redistribusi, serta what-if simulation. |

Dashboard membaca data hasil analisis yang telah dipilih pada tahap Dashboard Data Selection, bukan menjalankan ulang preprocessing atau training model ketika pengguna membuka aplikasi. File yang digunakan dashboard disimpan di `dashboard/data/`. Hasil analisis lengkap disimpan secara terpisah di `data/processed/`.

Pengguna dapat membuka dashboard melalui browser tanpa mengunduh dataset atau menjalankan notebook. Dashboard menyajikan analisis historis, bukan pemantauan kondisi Divvy secara real-time.

## 8. Repository Structure

```text
uas-2802467911-MOVE/
├── .streamlit/
│   └── config.toml
├── dashboard/
│   ├── data/
│   ├── app.py
│   ├── components.py
│   └── styles.css
├── data/
│   ├── raw/
│   └── processed/
│       ├── silver/
│       └── gold/
├── notebook/
│   └── 2802467911_analysis.ipynb
├── pipeline/
│   └── data_pipeline.png
├── README.md
└── requirements.txt
```

- `data/raw/`: dataset mentah dan data geografis.
- `data/processed/silver/`: dataset bulanan hasil cleaning dalam format Parquet.
- `data/processed/gold/`: hasil feature engineering, agregasi, prediksi, dan simulasi yang disertakan dalam repository. File intermediate seperti `trip_features/` dapat dihasilkan ulang melalui notebook.
- `dashboard/data/`: salinan dataset terpilih yang dibutuhkan aplikasi Streamlit.
- `notebook/`: notebook utama beserta output analisis.
- `pipeline/`: diagram pipeline penelitian.
- `requirements.txt`: daftar dependensi Python.

**Submission status:** Final report (`report/`) dan dashboard screenshots (`dashboard/screenshots/`) akan ditambahkan setelah finalisasi. Daftar dependensi lengkap beserta versi library perlu diverifikasi sebelum pengumpulan akhir.

## 9. How to Run the Analysis Notebook

### Recommended — Google Colab

1. Buka [notebook di Google Colab](https://colab.research.google.com/github/tapaicelok/uas-2802467911-MOVE/blob/main/notebook/2802467911_analysis.ipynb).
2. Hubungkan runtime dan pastikan koneksi internet, RAM, dan ruang penyimpanan mencukupi.
3. Pastikan konfigurasi pada Section 0.2 menggunakan `USE_GOOGLE_DRIVE = False`.
4. Pastikan library yang diperlukan tersedia (lihat `requirements.txt` dan bagian Import Libraries).
5. Pilih **Runtime → Restart session and run all**. Untuk sesi baru, dapat menggunakan **Run all**.
6. Notebook akan membuat folder project, memeriksa ketersediaan dataset, mengunduh file yang belum tersedia dari sumber resmi, kemudian menjalankan preprocessing, feature engineering, analytics, dan dashboard data preparation secara berurutan.
7. Simpan output notebook apabila ingin mempertahankan hasil eksekusi. File dalam local runtime bersifat sementara.

Tidak diperlukan akses ke Google Drive pribadi penulis. Notebook menggunakan data yang berada pada folder kerja yang dikonfigurasi; jika file tidak tersedia, ingestion akan mengunduh data dari sumber resmi. Salinan dataset di repository juga tersedia untuk dokumentasi dan pemeriksaan.

**Execution note:** Preprocessing jutaan record dan training Random Forest membutuhkan sumber daya komputasi yang memadai. Mode local runtime telah dijalankan dari awal sampai akhir oleh penulis berdasarkan pengujian submission.

### Optional — Run the dashboard locally

Clone repository menggunakan GitHub Desktop atau Git, buka terminal di folder utama repository, lalu jalankan:

```bash
pip install -r requirements.txt
streamlit run dashboard/app.py
```

Cara ini menjalankan dashboard menggunakan dataset yang sudah tersedia di `dashboard/data/`, tanpa training ulang. Untuk sekadar melihat dashboard, gunakan link Streamlit di atas.

## 10. Research Limitations

- Data hanya mencakup tahun 2025 dan sebagian perjalanan tidak memiliki informasi stasiun yang lengkap.
- Station ID yang telah diharmonisasi belum tentu mewakili lokasi fisik yang unik.
- Model hanya mencakup 200 Station ID terpilih dan kemampuan memprediksi net flow serta mendeteksi imbalance masih terbatas.
- Data tidak mencakup stok sepeda aktual, kapasitas stasiun, cuaca, atau kejadian khusus.
- Simulasi tidak memperhitungkan biaya, waktu perjalanan kendaraan redistribusi, dan rute aktual. Metode greedy tidak menjamin solusi optimal global.

MOVE merupakan **decision support system**, bukan sistem redistribusi otomatis. Rekomendasi harus diverifikasi dengan informasi operasional aktual sebelum diterapkan.

## 11. AI Tool Disclosure

ChatGPT digunakan sebagai alat bantu dalam penyusunan dan penjelasan kode Python, debugging, diskusi metode analisis dan visualisasi, pengembangan dashboard Streamlit, pembuatan diagram pipeline, serta dokumentasi GitHub. Contoh permintaan selama pengembangan project (diringkas):

- Membuat notebook dapat dijalankan tanpa akses Google Drive pribadi dan menambahkan automatic data ingestion.
- Menjelaskan KPI, visualisasi, dan fungsi masing-masing halaman dashboard.
- Merevisi diagram data pipeline agar lebih rinci dan memenuhi ketentuan UAS.

Output AI disesuaikan dengan struktur project MOVE, termasuk konfigurasi penyimpanan, pemilihan data dashboard, desain navbar, dan dokumentasi repository. Penulis menjalankan dan memeriksa hasil notebook serta melakukan pengujian aplikasi secara bertahap. Seluruh hasil analisis berasal dari dataset Divvy dan pengolahan dalam notebook, bukan data sintetis yang dihasilkan AI. Penulis bertanggung jawab atas kode, hasil, interpretasi, dan klaim yang disampaikan. Disclosure lebih rinci akan dicantumkan pada appendix final report.

---

<div align="center">

**MOVE — Smarter Mobility, Better Decisions.**

Enterprise Analytics | Academic Project

</div>
