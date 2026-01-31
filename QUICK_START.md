# ⚡ Quick Start Guide

Panduan cepat untuk menjalankan Event Planning Simulator dalam 5 menit!

---

## 🎯 Langkah 1: Instalasi

### Windows

```bash
# 1. Download dan extract project
# 2. Buka Command Prompt di folder project
# 3. Jalankan:

setup.bat
```

### Mac/Linux

```bash
# 1. Download dan extract project
# 2. Buka Terminal di folder project
# 3. Jalankan:

chmod +x setup.sh
./setup.sh
```

**atau manual:**

```bash
pip install -r requirements.txt
```

---

## 🚀 Langkah 2: Jalankan Aplikasi

### Windows

```bash
run.bat
```

### Mac/Linux

```bash
./run.sh
```

**atau manual:**

```bash
streamlit run app.py
```

---

## 🌐 Langkah 3: Buka Browser

Aplikasi akan otomatis terbuka di browser Anda pada:

```
http://localhost:8501
```

---

## 🔑 Langkah 4: Login

Gunakan salah satu demo account:

**Free Account:**
```
Email: demo@example.com
Password: demo123
```

**Premium Account (untuk test fitur premium):**
```
Email: premium@example.com
Password: premium123
```

---

## 📊 Langkah 5: Coba Simulasi

1. **Klik menu "📊 Simulator"**
2. **Isi form dengan data default atau sesuaikan:**
   - Pilih jenis event (misal: Konser)
   - Set budget (misal: Rp 100 juta)
   - Atur attendance (misal: 2000 orang)
3. **Klik "🚀 Hitung Simulasi"**
4. **Lihat hasil:**
   - Total Revenue
   - Profit Bersih
   - ROI
   - Skor Risiko
   - Grafik interaktif

---

## 💡 Tips Pertama Kali

### Untuk Pemula:
- Mulai dengan jenis event **"Seminar"** (paling sederhana)
- Gunakan budget default Rp 50-100 juta
- Set durasi 6 bulan
- Pilih format **"Offline"** terlebih dahulu

### Untuk Advanced:
- Coba **"Konser"** dengan budget >Rp 200 juta
- Ubah format ke **"Hybrid"**
- Eksplorasi fitur Premium (login dengan premium account)
- Download hasil ke Excel/PDF

---

## 🎓 Contoh Simulasi Lengkap

### Simulasi Event Konser

**Input:**
```
Jenis Event: Konser
Budget Awal: Rp 100 juta
Contingency: Rp 20 juta
Durasi: 8 bulan
Format: Hybrid
Attendance: 3000 orang
Venue Cost: Rp 30 juta
Catering: 15%
Promosi: 20%
Pajak: 11%
Inflasi: 5.5%
Drawdown: 15%
```

**Expected Output:**
```
Total Revenue: ~Rp 380 juta
Total Costs: ~Rp 95 juta
Net Profit: ~Rp 285 juta
Profit %: ~300%
ROI Annual: ~500%
Risk Score: ~35 (Sedang)
```

---

## 🔓 Unlock Premium Features

Untuk mencoba fitur premium:

1. Login dengan account premium, atau
2. Dari account free, klik **"💳 Subscription"**
3. Masukkan kode verifikasi: **`PREMIUM2026`**
4. Klik **"Verifikasi"**

**Fitur Premium yang akan unlock:**
- ⚠️ Simulasi Worst-Case Scenario
- 📄 Export PDF
- 🤖 AI Budget Optimization

---

## ❓ Troubleshooting

### Error: "Module not found"
```bash
pip install -r requirements.txt
```

### Error: "Port already in use"
```bash
streamlit run app.py --server.port 8502
```

### Aplikasi tidak muncul di browser
Buka manual: `http://localhost:8501`

### Lupa password demo account?
Lihat kembali di atas atau di halaman login

---

## 📚 Next Steps

Setelah mencoba quick start:

1. **Baca USER_GUIDE.md** - Tutorial lengkap penggunaan
2. **Baca USAGE_GUIDE.md** - Tips & best practices
3. **Eksplorasi fitur premium** - Simulasi advanced
4. **Export hasil** - Download PDF/Excel
5. **Baca DEPLOYMENT.md** - Deploy ke cloud (optional)

---

## 📞 Butuh Bantuan?

📧 **Email:** aryhharyanto@proton.me

---

**Selamat mencoba! 🎉**

*Quick Start Guide v1.0 - January 2026*
