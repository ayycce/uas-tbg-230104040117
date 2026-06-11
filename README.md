# ⚡ Smart Energy Consumption Analytics

> Sistem Monitoring dan Prediksi Beban Daya Kawasan Industri Berbasis Big Data & IoT.

<div align="center">
  <img src="https://img.shields.io/badge/Apache%20Spark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white" alt="Spark">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/Scikit_Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" alt="Scikit">
</div>

---

## 📌 Identitas Mahasiswa

* **Nama:** Aisyah Safitri
* **NIM:** 230104040117
* **Kelas:** TI23B
* **Mata Kuliah:** Teknologi Big Data (Ujian Akhir Semester Genap 20252)
* **Dosen:** Muhayat, M.IT

---

## 📖 Deskripsi Proyek

Repositori ini merupakan implementasi Ujian Akhir Semester (UAS) untuk merancang *Big Data Pipeline*. Sistem ini bertujuan untuk memonitor konsumsi energi dari berbagai kawasan (Industrial_A, Industrial_B, dan Residential_C) melalui simulasi data sensor IoT, serta memprediksi potensi lonjakan beban listrik menggunakan *Machine Learning*.

### 🏗️ Arsitektur Pipeline

`Energy Sensor (IoT Dummy)` ➡️ `PySpark ETL` ➡️ `Parquet Data Warehouse` ➡️ `Machine Learning (Linear Regression)` ➡️ `Streamlit Real-Time Dashboard`

---

## 📊 Analisis Jam Konsumsi Tertinggi (Insight)

Pemrosesan data menggunakan Apache Spark dan visualisasi melalui *dashboard* Streamlit selama 150 menit waktu simulasi menghasilkan analisis sebagai berikut:

1. **Distribusi Beban Daya Sektor:**
   Sistem memproses data dan mencatat total konsumsi energi sebesar **248.889 kWh** secara keseluruhan. Sektor yang menyumbang beban listrik terboros/tertinggi adalah **Industrial_A** dengan total konsumsi mencapai **85.133 kWh**.

2. **Puncak Jam Sibuk (Overload Risk):**
   Grafik *Line Plotly* (Distribusi Beban Listrik) menunjukkan fluktuasi tarikan daya listrik yang sangat dinamis. Lonjakan konsumsi ekstrem (*peak hour*) tercatat pada sektor **Industrial_B** (garis merah) di sekitar pukul **08:50**, serta sektor **Residential_C** (garis biru) pada pukul **08:10**, di mana keduanya menembus angka penggunaan daya di atas **7.000 kWh**. Sektor Industrial_A (garis hijau) menunjukkan tren yang lebih stabil di kisaran 5.000 - 6.500 kWh.

3. **Prediksi AI (Linear Regression):**
   Model *Machine Learning* telah dilatih menggunakan data agregasi berbasis jam (*hour*). Pengujian pada sistem menunjukkan:
   * Pada saat siang hari (pukul **12:00**), AI memprediksi rata-rata tarikan daya listrik mencapai **568 kWh** per sensor.
   * Pada dini hari (pukul **05:00**), prediksi turun tipis di angka **543 kWh** per sensor.
   * Sistem secara otomatis melabeli angka-angka tersebut ke dalam indikator warna interaktif **Status Beban Listrik: SEDANG (Aman)**.

**Kesimpulan Industri:** Penerapan arsitektur Big Data dengan kolom penyimpanan format Parquet terbukti sangat efisien untuk memproses *streaming* data sensor energi secara *real-time*. Hasil prediksi model regresi linier ini dapat dimanfaatkan oleh perusahaan utilitas listrik untuk mengatur distribusi daya cadangan (*grid management*) secara proaktif sebelum kawasan mengalami pemadaman akibat *overload*.

---

## ⚙️ Cara Menjalankan Sistem (How to Run)

**1. Persiapan Environment (Linux/WSL)**

```bash
python3 -m venv venv
source venv/bin/activate
pip install pyspark streamlit plotly scikit-learn pandas setuptools
```

**2. Eksekusi Spark ETL & Generate Parquet**

```bash
python main_uas_230104040117.py
```

**3. Jalankan Monitoring Dashboard**

```bash
streamlit run dashboard_uas_230104040117.py
```

(Dashboard otomatis terbuka di http://localhost:8501)

---

Dibuat dengan dedikasi untuk UAS Teknologi Big Data 2026.