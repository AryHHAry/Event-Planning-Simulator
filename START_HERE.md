# 🎪 Event Planning Simulator Indonesia

## ✨ Selamat Datang! / Welcome!

Terima kasih telah mengunduh **Event Planning Simulator** - tools simulasi perencanaan event untuk pasar Indonesia dengan proyeksi profit dan analisis risiko yang realistis.

---

## 🚀 Mulai Sekarang (Start Now!)

### Langkah 1: Pilih Panduan Anda

**👉 Saya Pemula - Ingin Cepat Mencoba**  
📖 Baca: [QUICK_START.md](QUICK_START.md) (5 menit)

**👉 Saya Event Organizer - Ingin Panduan Lengkap**  
📖 Baca: [USER_GUIDE.md](USER_GUIDE.md) (20 menit)

**👉 Saya Developer - Ingin Deploy/Customize**  
📖 Baca: [DEPLOYMENT.md](DEPLOYMENT.md) (30 menit)

---

### Langkah 2: Install & Run

**Windows:**
```bash
# Double-click atau run di Command Prompt:
setup.bat
run.bat
```

**Mac/Linux:**
```bash
chmod +x setup.sh run.sh
./setup.sh
./run.sh
```

**Manual:**
```bash
pip install -r requirements.txt
streamlit run app.py
```

Aplikasi akan terbuka di browser: `http://localhost:8501`

---

### Langkah 3: Login & Coba

**Demo Accounts:**

Free Account:
```
Email: demo@example.com
Password: demo123
```

Premium Account (untuk test fitur premium):
```
Email: premium@example.com
Password: premium123
```

---

## 📚 Dokumentasi Lengkap

Semua file dokumentasi tersedia di folder ini:

### 📘 Untuk User
- **[README.md](README.md)** - Overview project, fitur, vision
- **[QUICK_START.md](QUICK_START.md)** - Mulai dalam 5 menit ⚡
- **[USER_GUIDE.md](USER_GUIDE.md)** - Tutorial lengkap penggunaan
- **[USAGE_GUIDE.md](USAGE_GUIDE.md)** - Tips, best practices, FAQ
- **[INSTALASI.md](INSTALASI.md)** - Panduan instalasi detail

### 🔧 Untuk Developer
- **[DEPLOYMENT.md](DEPLOYMENT.md)** - Deploy ke cloud
- **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** - Struktur kode
- **[API_DOCUMENTATION.md](API_DOCUMENTATION.md)** - Future API

### ⚖️ Legal
- **[LICENSE](LICENSE)** - Lisensi proprietary (**wajib baca!**)
- **[CHANGELOG.md](CHANGELOG.md)** - Riwayat versi

### 📑 Index
- **[INDEX.md](INDEX.md)** - Index lengkap semua dokumentasi
- **[SUMMARY.md](SUMMARY.md)** - Executive summary

---

## 🎯 Fitur Utama

### ✅ Free Features
- Simulasi budget & profit unlimited
- 4 jenis event (Seminar, Konser, Corporate, Wedding Expo)
- Proyeksi revenue dengan inflasi & risiko
- Grafik interaktif (Pie, Line, Bar charts)
- Export ke Excel
- Multi-language (Indonesia & English)

### ⭐ Premium Features ($10 USD/bulan)
- Simulasi worst-case scenario detail
- Export laporan PDF profesional
- AI Budget Optimization (PuLP)
- Analisis risiko mendalam
- Support prioritas

---

## 💡 Quick Example

**Simulasi Konser:**

Input:
- Budget: Rp 100 juta
- Attendance: 2000 orang
- Format: Hybrid
- Durasi: 6 bulan

Output:
- Revenue: ~Rp 270 juta
- Profit: ~Rp 194 juta (257%)
- ROI Tahunan: ~2891%
- Risk Score: 25/100 (Rendah)

---

## ⚠️ Penting Untuk Diketahui

### Disclaimer
Ini adalah **simulasi edukatif** berdasarkan data historis. Hasil **TIDAK MENJAMIN** kesuksesan event di dunia nyata.

**Selalu konsultasikan dengan:**
- Event organizer profesional
- Financial advisor
- Legal counsel

Sebelum membuat keputusan bisnis final.

---

### Lisensi
Tool ini adalah **proprietary software** dan **BUKAN open-source**.

❌ Tidak boleh:
- Didistribusikan ulang
- Dimodifikasi tanpa izin
- Digunakan komersial tanpa lisensi

✅ Boleh:
- Digunakan untuk personal/edukasi
- Dicoba selama 14 hari (free trial)

Baca selengkapnya: [LICENSE](LICENSE)

---

## 📊 Data Source

Simulator menggunakan data dari:
- **Kemenparekraf** - Data attendance & revenue event Indonesia
- **BPS** - Inflasi tahunan 2020-2025 (rata-rata 4-6%)
- **OJK** - Benchmark ROI & volatilitas

---

## 🛠️ Technology Stack

- **Python 3.8+**
- **Streamlit** - Web framework
- **Pandas & NumPy** - Data processing
- **Plotly** - Interactive charts
- **PuLP** - AI optimization
- **FPDF** - PDF generation

---

## 📞 Support & Contact

### Pertanyaan Umum
📧 **Email:** aryhharyanto@proton.me

### Bug Report
Include:
- Error message
- Screenshot
- Steps to reproduce

### Commercial Licensing
For:
- White-label solutions
- Custom development
- Enterprise deployment

Contact: aryhharyanto@proton.me

### Payment Info
- **PayPal:** pradary@gmail.com
- **Subscription:** $10 USD/bulan
- **Kode Verifikasi Demo:** PREMIUM2026

---

## 🗺️ Roadmap

### Version 1.0 (Current) ✅
- ✅ Simulasi 4 jenis event
- ✅ Grafik interaktif
- ✅ Export Excel & PDF
- ✅ AI Budget Optimization
- ✅ Multi-language

### Version 1.1 (Q2 2026)
- Mobile responsive improvements
- Additional event types
- Enhanced analytics dashboard

### Version 2.0 (Q4 2026)
- API Integration (Kemenparekraf, BPS)
- Machine Learning predictions
- Collaboration features
- Mobile app (iOS & Android)

---

## 🎓 Learning Resources

### Video Tutorials (Planned)
- Coming soon on YouTube

### Blog Posts (Planned)
- Case studies Indonesian events
- Best practices event planning
- ROI optimization strategies

### Community (Planned)
- Forum diskusi
- User case sharing
- Q&A sessions

---

## ✅ Quick Checklist

Sebelum mulai, pastikan:

- [ ] Python 3.8+ terinstall
- [ ] pip available
- [ ] Dependencies terinstall (`pip install -r requirements.txt`)
- [ ] Sudah baca [LICENSE](LICENSE)
- [ ] Sudah baca [QUICK_START.md](QUICK_START.md) atau [USER_GUIDE.md](USER_GUIDE.md)
- [ ] Punya internet connection (untuk download dependencies)
- [ ] Punya browser modern (Chrome, Firefox, Safari, Edge)

---

## 🌟 Tips Sukses

1. **Mulai Sederhana** - Gunakan event "Seminar" pertama kali
2. **Gunakan Defaults** - Parameter default sudah optimal
3. **Perhatikan Risk Score** - Jika >60, review ulang budget
4. **Bandingkan Format** - Coba Online vs Offline vs Hybrid
5. **Export Hasil** - Simpan simulasi penting
6. **Coba Premium** - Worst-case simulation sangat berguna
7. **Konsultasi Profesional** - Gunakan hasil sebagai starting point

---

## 🎉 Siap Memulai?

### Option 1: Quick Start (5 menit)
```bash
./run.sh  # atau run.bat di Windows
```

### Option 2: Baca Panduan Lengkap
📖 [USER_GUIDE.md](USER_GUIDE.md)

### Option 3: Lihat Semua Dokumentasi
📚 [INDEX.md](INDEX.md)

---

## 🔗 Quick Links

| Link | Deskripsi |
|------|-----------|
| [QUICK_START.md](QUICK_START.md) | Mulai dalam 5 menit |
| [USER_GUIDE.md](USER_GUIDE.md) | Tutorial lengkap |
| [USAGE_GUIDE.md](USAGE_GUIDE.md) | Tips & FAQ |
| [DEPLOYMENT.md](DEPLOYMENT.md) | Deploy ke cloud |
| [LICENSE](LICENSE) | Lisensi & terms |
| [INDEX.md](INDEX.md) | Index dokumentasi |

---

## 📱 Screenshots

*(Akan ditambahkan di versi berikutnya)*

---

## ❓ FAQ Cepat

**Q: Apakah gratis?**  
A: Ya, versi free dengan fitur terbatas. Premium $10/bulan untuk fitur lengkap.

**Q: Apakah open source?**  
A: Tidak. Ini proprietary software. Baca [LICENSE](LICENSE).

**Q: Bisa digunakan untuk komersial?**  
A: Perlu lisensi komersial. Hubungi aryhharyanto@proton.me

**Q: Akurat tidak hasilnya?**  
A: Ini simulasi berbasis data historis. Gunakan sebagai panduan, bukan jaminan.

**Q: Butuh internet?**  
A: Hanya untuk install. Setelah itu bisa offline.

---

## 🙏 Terima Kasih

Terima kasih telah menggunakan Event Planning Simulator!

Kami harap tools ini membantu Anda merencanakan event yang sukses dan profitable.

**Happy Planning! 🎊**

---

**Created with ❤️ by Ary HH**  
**For Indonesian Event Organizers**

📧 aryhharyanto@proton.me  
💳 pradary@gmail.com (PayPal)

---

*Version 1.0.0 - January 30, 2026*  
*© 2026 Ary HH. All Rights Reserved.*
