# 📖 Panduan Lengkap Penggunaan Event Planning Simulator

## Daftar Isi
1. [Pendahuluan](#pendahuluan)
2. [Login & Registrasi](#login--registrasi)
3. [Navigasi Aplikasi](#navigasi-aplikasi)
4. [Tutorial Step-by-Step](#tutorial-step-by-step)
5. [Interpretasi Hasil](#interpretasi-hasil)
6. [Fitur Premium](#fitur-premium)
7. [Tips & Best Practices](#tips--best-practices)
8. [FAQ](#faq)

---

## Pendahuluan

Event Planning Simulator adalah tools simulasi perencanaan event yang membantu Anda:
- Menghitung proyeksi revenue dan profit
- Menganalisis risiko berdasarkan kondisi pasar Indonesia
- Membandingkan berbagai format event (Online/Offline/Hybrid)
- Mengoptimalkan alokasi budget untuk maksimalkan ROI

---

## Login & Registrasi

### Demo Accounts

**Free Account:**
```
Email: demo@example.com
Password: demo123
```

**Premium Account:**
```
Email: premium@example.com
Password: premium123
```

### Mengaktifkan Premium

1. Login dengan akun free
2. Klik menu **"💳 Subscription"**
3. Pilih metode pembayaran:
   - PayPal: pradary@gmail.com
   - Visa/Mastercard
   - QRIS
4. Masukkan kode verifikasi: `PREMIUM2026`
5. Klik **"Verifikasi"**

---

## Navigasi Aplikasi

### Menu Utama

| Menu | Deskripsi |
|------|-----------|
| 🏠 **Beranda** | Informasi aplikasi dan fitur |
| 📊 **Simulator** | Halaman utama simulasi event |
| 💳 **Subscription** | Upgrade ke Premium |
| 📖 **Panduan** | Tutorial dan formula |
| 👤 **Profil** | Informasi akun Anda |

### Bahasa

Aplikasi mendukung 2 bahasa:
- 🇮🇩 Indonesia (default)
- 🇬🇧 English

Ubah bahasa melalui dropdown di sidebar.

---

## Tutorial Step-by-Step

### Langkah 1: Profil Event

**Apa yang harus diisi:**
- **Skala Event:** Kecil / Menengah / Besar
- **Profil Risiko:** Rendah / Sedang / Tinggi

**Tips:**
- Skala "Besar" = attendance >1000 orang
- Risiko "Tinggi" = event outdoor atau konser musik

---

### Langkah 2: Budget & Strategi

**Input yang diperlukan:**

| Field | Default | Rentang | Penjelasan |
|-------|---------|---------|------------|
| **Budget Awal** | Rp 50 juta | Rp 10-1000 juta | Budget operasional utama |
| **Contingency Fund** | Rp 10 juta | Rp 0-100 juta | Dana cadangan untuk risiko |
| **Durasi Persiapan** | 6 bulan | 1-24 bulan | Waktu dari planning ke eksekusi |
| **Format Event** | Offline | Offline/Online/Hybrid | Model pelaksanaan |

**Rekomendasi:**
- Contingency = **15-20%** dari budget total
- Durasi minimal **3 bulan** untuk event besar
- Format **Hybrid** untuk meminimalkan risiko

---

### Langkah 3: Instrumen & Parameter

**Pilih Jenis Event:**

| Jenis Event | Revenue Range | Volatilitas | Default Attendance |
|-------------|---------------|-------------|-------------------|
| **Seminar** | Rp 50-100 juta | 5% (rendah) | 200 orang |
| **Konser** | >Rp 200 juta | 30% (tinggi) | 2000 orang |
| **Corporate Gathering** | Rp 100-300 juta | 10% (sedang) | 500 orang |
| **Wedding Expo** | Rp 80-200 juta | 15% (sedang) | 500 orang |

**Input Biaya:**

```
📍 Venue Cost: Rp 20 juta (default)
   - Indoor venue: Rp 15-30 juta
   - Outdoor venue: Rp 30-50 juta

🍽️ Catering: 15% dari budget
   - Snack only: 10-15%
   - Full meal: 20-30%

📢 Promosi: 10% dari budget
   - Digital only: 5-10%
   - Digital + Traditional: 15-25%

💰 Pajak: 11% (PPN default)
   - PPh Hiburan: 10-15% (untuk konser/hiburan)
   - PPN: 11% (standar)
```

---

### Langkah 4: Faktor Ekonomi

**Inflasi Tahunan:**
- Default: **5%** (rata-rata BPS 2020-2025)
- Range: 0-15%
- Digunakan untuk menghitung profit riil

**Worst-Case Drawdown:**
- Default: **10%** (penurunan attendance)
- Konser outdoor: 20-30% (risiko cuaca)
- Event indoor: 5-10%
- Pandemi scenario: 30-50%

---

### Langkah 5: Hitung Simulasi

Klik tombol **"🚀 Hitung Simulasi"**

Aplikasi akan menghitung:
1. ✅ Total Revenue (berdasarkan attendance × harga tiket)
2. ✅ Total Biaya (venue + catering + promosi + pajak + inflasi)
3. ✅ Profit Bersih (revenue - biaya)
4. ✅ ROI Tahunan (CAGR)
5. ✅ Profit Riil (setelah inflasi)
6. ✅ Skor Risiko (0-100)

---

## Interpretasi Hasil

### Metrik Utama

**1. Total Revenue**
```
= Attendance × Harga Tiket × Format Multiplier × (1 - Drawdown%)

Offline: 100% revenue
Online: 60% revenue (konversi lebih rendah)
Hybrid: 85% revenue
```

**2. Profit Percentage**
```
= (Revenue - Total Biaya) / Total Biaya × 100%

> 15%  → ✅ Excellent (hijau)
5-15%  → ℹ️ Moderate (kuning)
< 5%   → ⚠️ Low (merah)
```

**3. ROI Tahunan (CAGR)**
```
= ((Revenue / Total Biaya)^(12/bulan) - 1) × 100%

Benchmark:
- Seminar: 5-12%
- Konser: 10-20%
- Corporate: 7-10%
- Wedding Expo: 8-15%
```

**4. Skor Risiko**
```
= Volatilitas × 100 + Drawdown + (100 - Profit%)

0-30   → 🟢 Risiko Rendah
30-60  → 🟡 Risiko Sedang
60-100 → 🔴 Risiko Tinggi
```

---

### Grafik & Visualisasi

**Tab 1: Breakdown Biaya (Pie Chart)**
- Melihat proporsi biaya per kategori
- Identifikasi area untuk optimasi

**Tab 2: Proyeksi Revenue (Line Chart)**
- Melihat pertumbuhan revenue bulanan
- Confidence interval (±15%) menunjukkan uncertainty
- Perbandingan Online vs Offline (untuk Hybrid)

**Tab 3: Perbandingan Skenario (Bar Chart)** 🔒 Premium
- Base Case: Kondisi normal
- Worst Case: Attendance -20%, drawdown +10%
- Best Case: Attendance +10%, drawdown -5%

---

## Fitur Premium

### 1. Simulasi Worst-Case Scenario

**Cara menggunakan:**
- Upgrade ke Premium
- Klik tab "Perbandingan Skenario"
- Lihat 3 skenario: Base / Worst / Best

**Manfaat:**
- Persiapan mitigasi risiko
- Estimasi kerugian maksimal
- Perencanaan contingency yang lebih baik

---

### 2. Export PDF

**Cara menggunakan:**
- Setelah simulasi, klik **"📄 Download PDF"**
- File PDF akan ter-download otomatis

**Isi PDF:**
- Event details (jenis, format, durasi, attendance)
- Financial results (revenue, costs, profit, ROI)
- Cost breakdown detail
- Scenario analysis (jika Premium)
- Recommendations

---

### 3. Optimasi Budget AI

**Cara menggunakan:**
- Klik tombol **"🤖 Optimasi Budget AI"**
- Tunggu algoritma PuLP menghitung

**Output:**
```
✅ Optimasi berhasil!
Venue: 35.2%
Catering: 18.5%
Promosi: 24.3%
```

**Algoritma:**
- Linear Programming menggunakan PuLP
- Constraint: Total alokasi ≤100%, minimum per kategori
- Objective: Maksimalkan expected revenue

---

## Tips & Best Practices

### 💡 Perencanaan Budget

1. **Alokasi Contingency**
   ```
   Recommended: 15-20% dari total budget
   Event besar: 20-25%
   Event outdoor: 25-30%
   ```

2. **Ratio Biaya Ideal**
   ```
   Venue: 30-40%
   Catering: 15-20%
   Promosi: 15-25%
   Lain-lain: 15-25%
   ```

3. **Budget Promosi**
   ```
   Event berisiko rendah (seminar): 10-15%
   Event berisiko tinggi (konser): 20-30%
   ```

---

### 🎯 Optimasi Profit

**Format Event:**
- **Offline:** Profit margin tertinggi, risiko cuaca
- **Online:** Biaya rendah, profit margin moderat, reach luas
- **Hybrid:** Balance antara profit dan risiko

**Timing:**
- Hindari musim hujan untuk outdoor event
- Pertimbangkan hari libur nasional
- Cek kalender event kompetitor

**Pricing Strategy:**
```
Early Bird: -20% (untuk attendance awal)
Normal: 100%
On The Spot: +10-15%
```

---

### ⚠️ Mitigasi Risiko

**Checklist:**
- ✅ Asuransi event (untuk budget >Rp 100 juta)
- ✅ Backup venue indoor (untuk outdoor event)
- ✅ Refund policy yang jelas
- ✅ Contingency plan untuk pembatalan
- ✅ Diversifikasi revenue stream (sponsorship, merchandise)

**Red Flags:**
- 🚩 Profit margin <5%
- 🚩 Skor risiko >70
- 🚩 Contingency <10% dari budget
- 🚩 Attendance target terlalu optimis

---

## FAQ

### Q1: Apakah hasil simulasi akurat?

**A:** Simulasi menggunakan data historis dari Kemenparekraf, BPS, dan OJK. Namun, hasil adalah **estimasi** dan bisa berbeda dengan realita karena faktor eksternal (cuaca, pandemi, kebijakan pemerintah). Gunakan sebagai **panduan awal**, bukan jaminan.

---

### Q2: Berapa budget minimal untuk event profitable?

**A:** Tergantung jenis event:
- Seminar: Minimal Rp 30-50 juta
- Konser: Minimal Rp 200-300 juta
- Corporate: Minimal Rp 100-150 juta
- Wedding Expo: Minimal Rp 80-120 juta

---

### Q3: Format mana yang paling menguntungkan?

**A:** 
- **Offline:** Profit margin tertinggi (tapi risiko cuaca)
- **Online:** Biaya paling rendah (tapi konversi rendah)
- **Hybrid:** Balance terbaik (rekomendasi untuk pemula)

---

### Q4: Bagaimana cara menghitung harga tiket ideal?

**A:**
```
Formula:
Harga Tiket = (Total Biaya Target + Target Profit) / Expected Attendance

Example:
Total Biaya: Rp 60 juta
Target Profit: Rp 15 juta (25%)
Attendance: 300 orang

Harga = (60 juta + 15 juta) / 300 = Rp 250,000/orang
```

---

### Q5: Kapan sebaiknya upgrade ke Premium?

**A:** Upgrade jika Anda:
- ✅ Merencanakan event dengan budget >Rp 100 juta
- ✅ Perlu analisis worst-case scenario detail
- ✅ Ingin laporan profesional (PDF) untuk investor/sponsor
- ✅ Butuh optimasi budget berbasis AI

---

### Q6: Apakah ada refund jika event gagal?

**A:** Subscription fee **tidak ada refund**. Namun, simulator hanya tools planning - bukan jaminan kesuksesan event. Pastikan Anda memahami risiko sebelum subscribe.

---

### Q7: Bagaimana cara menghitung inflasi yang akurat?

**A:** Gunakan data BPS:
- Inflasi Indonesia 2020-2025: rata-rata **4-6%**
- Untuk proyeksi jangka panjang (>1 tahun), gunakan **5-6%**
- Untuk projections konservatif, gunakan **6-8%**

---

### Q8: Apa yang harus dilakukan jika skor risiko tinggi (>70)?

**A:**
1. ✅ Review ulang budget (apakah terlalu optimis?)
2. ✅ Tingkatkan contingency fund
3. ✅ Pertimbangkan format hybrid (kurangi risiko)
4. ✅ Cari sponsor untuk diversifikasi revenue
5. ✅ Konsultasi dengan profesional event organizer

---

## 📞 Bantuan Lebih Lanjut

Jika Anda membutuhkan bantuan:

📧 **Email Support:** aryhharyanto@proton.me

**Waktu respon:** 1-2 hari kerja

**Layanan yang tersedia:**
- Bug report
- Feature request
- Konsultasi premium (berbayar)
- Custom development

---

**Selamat merencanakan event sukses Anda! 🎉**

---

*Last Updated: Januari 2026*  
*Version: 1.0*  
*Author: Ary HH*
