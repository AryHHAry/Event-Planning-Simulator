# 🎯 Event Planning Simulator

**Simulasi Planning Event Efektif untuk Pasar Indonesia**

Web application untuk simulasi perencanaan event dengan proyeksi revenue, profit, dan analisis risiko berdasarkan kondisi pasar Indonesia.

---

## 📋 Deskripsi

Event Planning Simulator adalah tools berbasis web yang membantu event organizer di Indonesia untuk:

- **Merencanakan budget** event dengan lebih akurat
- **Memproyeksikan revenue** berdasarkan attendance dan harga tiket
- **Menganalisis risiko** dengan mempertimbangkan faktor lokal (pandemi, cuaca, regulasi)
- **Membandingkan format** online vs offline vs hybrid
- **Mengoptimalkan alokasi budget** untuk maksimalkan profit
- **Mensimulasikan skenario** what-if untuk decision making

### Instrumen Event yang Didukung

1. **Seminar** - Revenue: Rp 50-100 juta, Volatilitas rendah (~5%)
2. **Konser** - Revenue: >Rp 200 juta, Volatilitas tinggi (~30%)
3. **Corporate Gathering** - ROI: 7-10%, Volatilitas sedang (~10%)
4. **Wedding Expo** - Revenue: ~Rp 120 juta, Volatilitas sedang (~15%)

---

## 🎯 Visi Project

Tools ini bertujuan memberikan simulasi planning event realistis di Indonesia, membantu organizer memahami profit vs risiko untuk keputusan cerdas dan edukasi manajemen event.

**Prinsip utama:** Semakin besar skala event, semakin besar risiko operasional.

---

## 🚀 Cara Menjalankan

### Prerequisites

- Python 3.8 atau lebih tinggi
- pip (Python package manager)

### Instalasi

1. Clone atau download repository ini
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Jalankan aplikasi:

```bash
streamlit run app.py
```

4. Buka browser di `http://localhost:8501`

---

## 💡 Fitur Utama

### 1. **Input Komprehensif**

**Profil Event:**
- Skala event (Kecil/Sedang/Besar)
- Profil risiko (Rendah/Sedang/Tinggi)

**Budget & Strategi:**
- Budget awal (default: Rp 50 juta)
- Contingency fund (default: Rp 10 juta)
- Waktu persiapan (1-24 bulan)
- Format (Online/Offline/Hybrid)

**Parameter Event:**
- Estimasi attendance
- Harga tiket
- Biaya venue, catering, promosi
- Pajak (PPh + PPN)

**Faktor Ekonomi:**
- Inflasi tahunan (default: 4-6% berdasarkan BPS)
- Worst-case scenario
- Volatilitas attendance

### 2. **Output & Analisis**

- **Proyeksi Revenue** dengan confidence interval
- **Profit Bersih** dan ROI tahunan (CAGR)
- **Profit Riil** setelah inflasi
- **Breakdown Biaya** detail per kategori
- **Skor Risiko** 0-100
- **Perbandingan** Online vs Offline vs Hybrid
- **Worst-Case Projection**
- **Rekomendasi Actionable**

### 3. **Visualisasi Interaktif**

- Line chart pertumbuhan revenue
- Pie chart alokasi biaya
- Bar chart breakdown revenue
- Confidence interval untuk uncertainty
- Perbandingan format event

### 4. **Fitur Premium** 🔒

**Simulasi What-If:**
- Ubah parameter real-time (attendance, harga tiket, inflasi, budget promosi)
- Lihat delta profit langsung

**Optimasi Budget:**
- Algoritma PuLP untuk alokasi optimal
- Rekomendasi konfigurasi terbaik berdasarkan profil risiko

**Export PDF:**
- Laporan lengkap dengan grafik dan tabel
- Summary dan rekomendasi

### 5. **Export Data**

- **CSV** - Data metrik utama
- **Excel** - Multiple sheets (Metrics, Costs)
- **PDF** - Laporan profesional (Premium)

### 6. **Subscription Model**

- **Free Trial:** 14 hari akses penuh
- **Premium:** Unlock semua fitur
  - What-If simulation
  - Budget optimization
  - PDF export
  - Akses unlimited

**Metode Pembayaran:**
- PayPal: $10 USD ke pradary@gmail.com
- Visa/Mastercard
- QRIS

---

## 📊 Metodologi & Formula

### Revenue Calculation

**Offline:**
```
Revenue = Attendance × Harga Tiket × (1 - Drawdown%)
```

**Online:**
```
Revenue = Attendance × Harga Tiket × 0.8 × (1 - Drawdown%)
```

**Hybrid:**
```
Revenue = (Offline Attendance × 0.7 + Online × 0.3) × Harga Tiket × (1 - Drawdown%)
```

### Cost Calculation

```
Total Biaya = (Venue + Catering + Promosi + Pajak) × Inflation Factor
Inflation Factor = (1 + monthly_inflation)^months
```

### Profit Metrics

```
Profit Bersih = Revenue - Total Biaya
Profit Margin = (Profit Bersih / Total Biaya) × 100%
CAGR = ((Revenue / Total Biaya)^(12/months) - 1) × 100%
Profit Riil = Profit Bersih / Inflation Factor
```

### Risk Score

Dihitung berdasarkan:
- Volatilitas (0-40 poin)
- Worst-case scenario (0-30 poin)
- Profit margin (0-20 poin)
- Event scale (0-10 poin)

**Total: 0-100** (semakin tinggi = semakin berisiko)

---

## 📚 Data Historis

Simulasi menggunakan data historis dari:

- **Kemenparekraf** - Attendance dan revenue event Indonesia
- **BPS** - Inflasi tahunan 2020-2025 (rata-rata 4-6%)
- **OJK** - Benchmark ROI dan profit margin

Contoh benchmark:
- Konser: ~15% profit margin
- Seminar: ~10% profit margin  
- Wedding Expo 2025: 500 peserta, ~12% profit

---

## 🔐 Keamanan & Privacy

- **Autentikasi sederhana** untuk demo (email/password)
- **Session state** untuk data persistence
- **Anonymized logging** untuk aggregate insights (future)
- **No external API** pada versi awal (data lokal)

---

## 🛠 Teknologi

**Backend:**
- Python 3.8+
- Streamlit (Web framework)
- PuLP (Optimization)
- Pandas & NumPy (Data processing)

**Visualization:**
- Matplotlib
- Plotly (Interactive charts)

**Export:**
- FPDF (PDF generation)
- OpenPyXL (Excel)

---

## 🚧 Roadmap & Future Development

### Planned Features

1. **API Integration:**
   - Kemenparekraf API untuk attendance real-time
   - BPS API untuk inflasi update
   
2. **Advanced Analytics:**
   - Machine learning untuk prediksi attendance
   - Sentiment analysis dari social media
   
3. **Collaboration:**
   - Multi-user planning
   - Team workspace
   
4. **Mobile App:**
   - iOS & Android native app
   - Offline mode

5. **Database Integration:**
   - PostgreSQL untuk historical data
   - Redis untuk caching

---

## ⚠️ Disclaimer

**PENTING:** Ini adalah simulasi kasar berdasarkan data historis dan asumsi. Bukan jaminan kesuksesan event. 

Hasil simulasi dapat berbeda dengan kenyataan karena:
- Faktor eksternal (pandemi, kebijakan pemerintah, cuaca ekstrem)
- Kondisi pasar yang berubah
- Kualitas eksekusi event
- Reputasi organizer/talent

**Konsultasi dengan profesional event management sangat direkomendasikan** untuk keputusan akhir.

---

## 📄 Lisensi & Penggunaan

**Non Open Source - Proprietary License**

© 2026 Ary HH - All Rights Reserved

- ❌ Tidak untuk redistribusi
- ❌ Tidak untuk modifikasi tanpa izin
- ❌ Tidak untuk penggunaan komersial tanpa lisensi
- ✅ Untuk penggunaan personal/edukasi dengan credit

Untuk pertanyaan lisensi atau kerjasama, hubungi:
📧 **aryhharyanto@proton.me**

---

## 👨‍💻 Author

**Ary HH**

📧 Email: aryhharyanto@proton.me  
🎯 Project: Event Planning Simulator  
🌍 Target: Pasar Indonesia

---

## 🙏 Acknowledgments

Data historis dari:
- Kementerian Pariwisata dan Ekonomi Kreatif (Kemenparekraf)
- Badan Pusat Statistik (BPS)
- Otoritas Jasa Keuangan (OJK)

---

## 📞 Support & Feedback

Untuk pertanyaan, bug report, atau saran:

📧 **aryhharyanto@proton.me**

---

**Last Updated:** Januari 2026  
**Version:** 1.0.0  
**Status:** Production Ready
