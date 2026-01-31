# 📖 Panduan Pengguna - Event Planning Simulator

Panduan lengkap penggunaan Event Planning Simulator untuk perencanaan event di Indonesia.

---

## 🎯 Pengenalan

Event Planning Simulator adalah tools berbasis web yang membantu Anda merencanakan event dengan lebih baik melalui simulasi finansial yang realistis. Tools ini memberikan proyeksi revenue, analisis risiko, dan rekomendasi actionable untuk berbagai jenis event di Indonesia.

### Siapa yang Dapat Menggunakan?

- **Event Organizer** - Planning dan budgeting event
- **Wedding Planner** - Simulasi wedding expo atau gathering
- **Corporate** - Perencanaan corporate gathering atau seminar
- **Promotor Musik** - Proyeksi profit konser
- **Mahasiswa/Akademisi** - Pembelajaran manajemen event
- **Entrepreneur** - Validasi ide bisnis event

---

## 🚀 Memulai

### 1. Akses Aplikasi

**Web Browser:**
- Buka `http://localhost:8501` (jika running locally)
- Atau kunjungi URL deployment (jika sudah di-deploy)

**Login:**
- Email: `demo@event.com`
- Password: `demo123`

Atau daftar akun baru untuk akses penuh.

### 2. Pilih Bahasa

Di sidebar kiri, pilih bahasa yang Anda inginkan:
- 🇮🇩 Indonesia
- 🇬🇧 English

---

## 📊 Langkah-langkah Simulasi

### Step 1: Profil Event

**Tentukan karakteristik event Anda:**

1. **Skala Event**
   - **Kecil:** < 200 peserta (contoh: seminar kecil, workshop)
   - **Sedang:** 200-1000 peserta (contoh: corporate gathering, konser lokal)
   - **Besar:** > 1000 peserta (contoh: music festival, expo besar)

2. **Profil Risiko**
   - **Rendah:** Event rutin, target audiens jelas (corporate gathering)
   - **Sedang:** Event baru tapi pasar jelas (seminar tematik)
   - **Tinggi:** Event outdoor, talent baru, pasar tidak pasti

**💡 Tips:**
- Skala besar + risiko tinggi = butuh contingency minimal 20%
- Skala kecil + risiko rendah = ideal untuk pemula

---

### Step 2: Budget & Strategi

**Tentukan alokasi dana dan strategi:**

1. **Budget Awal** (Rp)
   - Minimum: Rp 1 juta
   - Recommended: Rp 50 juta untuk event sedang
   - Cakup: venue, catering, promosi, dll

2. **Dana Contingency** (Rp)
   - Minimum: 10% dari budget awal
   - Recommended: 15-20% untuk risiko tinggi
   - Untuk: emergency, perubahan last-minute

3. **Waktu Persiapan** (Bulan)
   - Minimum: 1 bulan (event kecil/simple)
   - Recommended: 3-6 bulan (event sedang)
   - Ideal: 6-12 bulan (event besar)

4. **Format Event**
   - **Offline:** Traditional face-to-face
   - **Online:** Virtual event (Zoom, streaming)
   - **Hybrid:** Kombinasi offline + online

**💡 Tips:**
- Hybrid = reach lebih luas, biaya lebih efisien
- Online = overhead rendah, tapi engagement bisa turun
- Offline = engagement tinggi, tapi biaya venue besar

---

### Step 3: Instrumen & Parameter Event

**Detail event Anda:**

1. **Jenis Event**
   
   | Event | Revenue Range | Volatilitas | Karakteristik |
   |-------|---------------|-------------|---------------|
   | Seminar | Rp 50-100 juta | 5% | Stabil, B2B friendly |
   | Konser | > Rp 200 juta | 30% | High risk-high reward |
   | Corporate Gathering | 7-10% ROI | 10% | Kontrak jelas, reliable |
   | Wedding Expo | ~Rp 120 juta | 15% | Seasonal, vendor-dependent |

2. **Estimasi Jumlah Peserta**
   - Gunakan data historis jika ada
   - Atau gunakan default berdasarkan jenis event
   - Pertimbangkan: kapasitas venue, reach marketing, brand awareness

3. **Harga Tiket** (Rp)
   - Riset kompetitor terlebih dahulu
   - Pertimbangkan: value yang diberikan, target market
   - Formula: (Total biaya + profit target) / attendance

4. **Biaya Venue** (Rp)
   - Survey beberapa venue
   - Termasuk: sewa, setup, teknisi, cleaning
   - Tips: nego untuk long-term atau multi-event

5. **Biaya Catering** (% dari budget)
   - Default: 15%
   - Range: 10-30% tergantung skala
   - Termasuk: makanan, minuman, service

6. **Biaya Promosi** (% dari budget)
   - Default: 10%
   - Recommended: 15-20% untuk event baru
   - Channel: social media ads, influencer, billboard

7. **Pajak** (%)
   - PPh Hiburan: 10-15% (tergantung daerah)
   - PPN: 11%
   - Total default: 21%

**💡 Tips:**
- Konser: invest lebih di promosi (20-30%)
- Seminar: fokus pada konten dan speaker quality
- Corporate: networking value > entertainment

---

### Step 4: Faktor Ekonomi & Risiko

**Pertimbangkan kondisi eksternal:**

1. **Inflasi Tahunan** (%)
   - Default: 5% (rata-rata Indonesia 2020-2025)
   - Range historis: 4-6% (BPS)
   - Impact: biaya naik seiring waktu

2. **Worst-Case Penurunan Attendance** (%)
   - Pandemi: 30-50% drop
   - Cuaca buruk: 10-20% drop
   - Kompetitor: 5-15% drop
   - Default: 15%

3. **Volatilitas Attendance** (%)
   - Konser: 30% (sangat fluktuatif)
   - Seminar: 5% (stabil)
   - Corporate: 10% (cukup stabil)
   - Wedding Expo: 15% (seasonal)

**💡 Tips:**
- Event outdoor = volatilitas lebih tinggi
- Event B2B = lebih predictable
- Weekend event = attendance lebih tinggi

---

### Step 5: Jalankan Simulasi

**Klik tombol "🚀 Jalankan Simulasi"**

Sistem akan menghitung:
- Revenue projection
- Total biaya (termasuk inflasi)
- Profit bersih
- ROI tahunan (CAGR)
- Profit riil setelah inflasi
- Skor risiko
- Worst-case scenario

---

## 📈 Memahami Hasil

### Metrik Utama

1. **Proyeksi Revenue**
   - Total pendapatan dari tiket
   - Termasuk uncertainty (±volatilitas%)
   - Format: Rp XXX,XXX,XXX

2. **Profit Bersih**
   - Revenue - Total Biaya
   - Persentase margin profit
   - Indikator: 
     - < 10% = Margin tipis
     - 10-20% = Margin sehat
     - > 20% = Margin bagus

3. **ROI Tahunan (CAGR)**
   - Return on Investment per tahun
   - Compound Annual Growth Rate
   - Benchmark: > 15% = excellent

4. **Skor Risiko (0-100)**
   - 0-40: 🟢 Risiko rendah
   - 40-70: 🟡 Risiko sedang
   - 70-100: 🔴 Risiko tinggi
   
   Faktor: volatilitas + worst-case + profit margin + skala

### Visualisasi

1. **Pie Chart Biaya**
   - Alokasi per kategori
   - Identifikasi: mana yang paling besar?
   - Optimasi: bisa dikurangi tidak?

2. **Bar Chart Breakdown**
   - Detail per item biaya
   - Termasuk: venue, catering, promosi, pajak, inflasi

3. **Line Chart Pertumbuhan Revenue**
   - Proyeksi per bulan
   - Confidence interval (area abu-abu)
   - Untuk hybrid: ada perbandingan online vs offline

### Rekomendasi

Sistem akan memberikan saran berdasarkan:
- Profit margin Anda
- Format event
- Risiko yang teridentifikasi
- Jenis event
- Alokasi budget

**Contoh Rekomendasi:**
- "⚠️ Profit margin rendah (<10%). Pertimbangkan naikkan harga tiket atau kurangi biaya operasional."
- "💡 Format hybrid optimal. Alokasi 50% budget promosi ke channel online untuk potensi profit 8-12% dengan risiko rendah."
- "🔴 Risiko tinggi! Tingkatkan dana contingency minimal 20% dan siapkan plan B."

---

## 🔒 Fitur Premium

### What-If Simulation

**Fungsi:** Test berbagai skenario tanpa mengulang input dari awal

**Cara Pakai:**
1. Jalankan simulasi dasar terlebih dahulu
2. Expand "Simulasi What-If (Premium)"
3. Geser slider untuk ubah:
   - Attendance
   - Harga tiket
   - Inflasi
   - Budget promosi
4. Lihat perubahan profit secara real-time

**Use Case:**
- "Bagaimana jika attendance turun 20%?"
- "Berapa harga tiket optimal untuk profit maksimal?"
- "Pengaruh inflasi 10% terhadap profit?"

### Budget Optimization

**Fungsi:** Algoritma PuLP untuk alokasi budget optimal

**Cara Pakai:**
1. Klik "Jalankan Optimasi"
2. Sistem akan hitung alokasi terbaik untuk:
   - Venue
   - Catering
   - Promosi
   - Contingency
3. Berdasarkan: jenis event + profil risiko

**Output:**
- Persentase optimal per kategori
- Visualisasi bar chart
- Expected profit improvement

### PDF Export

**Fungsi:** Download laporan profesional lengkap

**Isi PDF:**
- Informasi event
- Metrik keuangan
- Breakdown biaya
- Rekomendasi
- Grafik (di future version)

**Format:** A4, PDF, siap print atau email

---

## 💳 Subscription

### Free Trial

- **Durasi:** 14 hari sejak pertama kali login
- **Akses:** Semua fitur termasuk premium
- **Limit:** Tidak ada
- **Setelah Trial:** Fitur premium terkunci

### Premium Subscription

**Harga:** $10 USD (atau ~Rp 150,000)

**Benefit:**
- ✅ What-If Simulation unlimited
- ✅ Budget Optimization
- ✅ PDF Export
- ✅ Priority support
- ✅ API Access (when available)
- ✅ No ads

**Cara Upgrade:**

1. Klik "Upgrade ke Premium" di sidebar
2. Pilih metode pembayaran:
   - **PayPal:** Transfer $10 ke pradary@gmail.com
   - **Visa/Mastercard:** Atas nama Ary HH
   - **QRIS:** Scan kode
3. Setelah transfer, email konfirmasi ke: aryhharyanto@proton.me
4. Anda akan menerima kode verifikasi
5. Masukkan kode di aplikasi
6. Premium activated! 🎉

---

## 📥 Export Data

### CSV Export

**Isi:**
- Metrik utama (revenue, biaya, profit, ROI)
- Format: tabular, mudah dibuka di Excel

**Cara:**
1. Setelah simulasi selesai
2. Scroll ke "Export Hasil"
3. Klik "Download CSV"
4. File otomatis terdownload

### Excel Export

**Isi:**
- Sheet 1: Metrics (metrik utama)
- Sheet 2: Costs (breakdown biaya detail)
- Format: .xlsx

**Cara:**
1. Klik "Download Excel"
2. Buka dengan Microsoft Excel atau Google Sheets
3. Bisa langsung edit atau analisis lebih lanjut

### PDF Export (Premium)

**Isi:**
- Cover page
- Event information
- Financial metrics
- Cost breakdown
- Recommendations
- Professional formatting

**Cara:**
1. Pastikan sudah Premium
2. Klik "Download PDF (Premium)"
3. File siap untuk:
   - Presentasi ke investor
   - Dokumentasi internal
   - Email ke stakeholders

---

## 🎓 Best Practices

### Planning Event Baru

1. **Start Conservative**
   - Gunakan data historis jika ada
   - Jika tidak, gunakan attendance default
   - Better under-promise, over-deliver

2. **Build Contingency**
   - Minimal 10% dari budget
   - 15-20% untuk event outdoor atau baru
   - Cover: cancellation, cuaca buruk, no-show

3. **Test Multiple Scenarios**
   - Base case
   - Best case (+20% attendance)
   - Worst case (-20% attendance)
   - Gunakan What-If simulation

4. **Validate dengan Market**
   - Survey calon peserta
   - Riset kompetitor
   - Check willingness to pay

### Optimasi Profit

1. **Maximize Revenue**
   - Pricing strategy: value-based, not cost-based
   - Upselling: VIP ticket, workshop tambahan
   - Sponsorship: vendor booth, logo placement

2. **Minimize Cost**
   - Nego venue untuk long-term deal
   - Bundling: catering + venue package
   - DIY marketing: social media vs paid ads

3. **Manage Risk**
   - Insurance untuk event besar
   - Refund policy yang jelas
   - Weather contingency plan

4. **Improve Attendance**
   - Early bird discount
   - Referral program
   - Strong social proof (testimonial, media coverage)

---

## ❓ FAQ

### Q: Apakah hasil simulasi 100% akurat?
**A:** Tidak. Ini adalah proyeksi berdasarkan data historis dan asumsi. Actual results dapat berbeda karena faktor eksternal (pandemi, cuaca, kompetitor).

### Q: Data historis dari mana?
**A:** Dari Kemenparekraf (attendance event Indonesia), BPS (inflasi), dan OJK (benchmark profit). Data ter-update sampai Januari 2025.

### Q: Bisa simulasi event spesifik saya?
**A:** Ya! Input manual semua parameter sesuai event Anda. Sistem akan adjust calculation.

### Q: Bagaimana cara dapat kode verifikasi Premium?
**A:** Setelah transfer pembayaran, email bukti transfer ke aryhharyanto@proton.me. Kode akan dikirim dalam 1x24 jam.

### Q: Apakah ada refund policy?
**A:** Tidak ada refund setelah kode verifikasi diterbitkan. Pastikan Anda sudah mencoba Free Trial terlebih dahulu.

### Q: Bisa untuk event internasional?
**A:** Saat ini fokus ke pasar Indonesia (currency Rp, pajak Indonesia). Tapi bisa digunakan sebagai reference dengan adjust currency dan tax rate.

### Q: Data saya aman?
**A:** Ya. Simulasi dilakukan lokal di browser/server. Tidak ada data sensitif yang dikirim ke pihak ketiga.

### Q: Bisa integrate dengan tools lain?
**A:** API sedang dalam development. Saat ini bisa export ke CSV/Excel lalu import ke tools lain.

### Q: Sistem support mobile?
**A:** Ya! UI responsif dan bisa dibuka di smartphone. Tapi untuk experience terbaik, gunakan desktop/laptop.

### Q: Bagaimana cara update tools ini?
**A:** Jika self-hosted: `git pull` lalu `pip install -r requirements.txt --upgrade`. Jika cloud: otomatis ter-update.

---

## 🆘 Troubleshooting

### Error: "Module not found"
**Solusi:**
```bash
pip install -r requirements.txt
```

### Error: "Port already in use"
**Solusi:**
```bash
# Ganti port
streamlit run app.py --server.port=8502
```

### Simulasi tidak muncul hasil
**Solusi:**
1. Pastikan semua field terisi
2. Refresh browser (F5)
3. Clear browser cache
4. Check console untuk error message

### Premium tidak aktif setelah input kode
**Solusi:**
1. Cek kode verifikasi (case-sensitive)
2. Logout lalu login kembali
3. Contact support: aryhharyanto@proton.me

---

## 📞 Support & Contact

**Email:** aryhharyanto@proton.me

**Response Time:**
- Normal inquiries: 1-2 hari kerja
- Premium support: < 24 jam
- Urgent issues: < 6 jam

**Include in email:**
- Subject: [Event Planning Simulator] Your Issue
- Screenshot (jika ada error)
- Steps to reproduce
- Your account email

---

## 📚 Resource Tambahan

### External Links

- **Kemenparekraf:** https://kemenparekraf.go.id
- **BPS (Inflasi):** https://www.bps.go.id
- **OJK:** https://www.ojk.go.id

### Recommended Reading

- "Event Planning 101" - MICE Indonesia
- "Financial Management for Event Organizers"
- "Risk Management in Event Industry"

### Community

- [Future] Discord server untuk user sharing
- [Future] Monthly webinar: tips & tricks
- [Future] Case study dari real events

---

**Happy Planning! 🎉**

Semoga Event Planning Simulator membantu Anda merencanakan event yang sukses dan profitable!

---

**Last Updated:** Januari 2026  
**Version:** 1.0.0  
**Author:** Ary HH (aryhharyanto@proton.me)
