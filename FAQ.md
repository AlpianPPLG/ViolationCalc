# ❓ FAQ - Frequently Asked Questions

## Kalkulator Pelanggaran v2.0

---

## 🎯 **PERTANYAAN UMUM**

### **Q1: Apa itu Kalkulator Pelanggaran?**
**A:** Aplikasi desktop untuk menghitung poin pelanggaran berdasarkan zona, indeks, dan masa waktu. Dilengkapi dengan fitur manajemen data, visualisasi dashboard, dan ekspor laporan Excel.

### **Q2: Apa saja fitur utama aplikasi ini?**
**A:** 
- 📊 **Kalkulator Poin** - Perhitungan otomatis poin pelanggaran
- 📋 **Manajemen Riwayat** - Lihat, cari, edit, dan hapus data lama
- 📈 **Dashboard Visual** - Grafik statistik dan analisa tren
- ⚙️ **Pengaturan Fleksibel** - Ubah zona, indeks, dan konfigurasi
- 📊 **Export Excel** - Laporan siap untuk dokumentasi resmi

### **Q3: Siapa yang bisa menggunakan aplikasi ini?**
**A:** 
- Staff HR/HRD perusahaan
- Supervisor dan Manager
- Tim Compliance
- Bagian Legal/Hukum
- Siapa saja yang mengelola sistem pelanggaran karyawan

---

## 🚀 **INSTALASI & SETUP**

### **Q4: Bagaimana cara install aplikasi?**
**A:**
```bash
# 1. Install Python dependencies
pip install ttkbootstrap pandas openpyxl matplotlib

# 2. Jalankan aplikasi
python main.py
```

### **Q5: Aplikasi tidak bisa dibuka, ada error import?**
**A:** Pastikan semua dependencies terinstall:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

Jika masih error, jalankan test:
```bash
python check_imports.py
```

### **Q6: Error "No module named 'ttkbootstrap'"?**
**A:** Install ttkbootstrap:
```bash
pip install ttkbootstrap
```

---

## 💻 **PENGGUNAAN APLIKASI**

### **Q7: Bagaimana cara menghitung poin pelanggaran baru?**
**A:**
1. Buka tab **📊 Kalkulator**
2. Isi data pelanggar (nama, lokasi, keterangan) - opsional
3. Pilih **Zona** dari dropdown
4. Pilih **Indeks** (muncul otomatis setelah pilih zona)
5. Pilih **Masa Waktu**
6. Klik tombol **🧮 Hitung**
7. Hasil akan muncul dan otomatis tersimpan

### **Q8: Bagaimana cara melihat data lama?**
**A:**
1. Buka tab **📋 Riwayat**
2. Semua data akan ditampilkan dalam tabel
3. Gunakan kotak **🔍 Cari** untuk filter data
4. Klik header kolom untuk mengurutkan

### **Q9: Bagaimana cara hapus data yang salah?**
**A:**
1. Di tab **📋 Riwayat**, pilih data yang ingin dihapus
2. Tahan **Ctrl** sambil klik untuk pilih multiple data
3. Klik tombol **🗑️ Hapus Terpilih**
4. Konfirmasi penghapusan

### **Q10: Bagaimana cara export ke Excel?**
**A:**
1. Di tab **📋 Riwayat**, klik **📊 Export Excel**
2. File akan disimpan di folder `exports/`
3. Pilih "Ya" untuk membuka lokasi file
4. File siap dikirim atau dicetak

---

## 📊 **DASHBOARD & ANALISA**

### **Q11: Apa fungsi tab Dashboard?**
**A:** Dashboard menampilkan:
- **Total Pelanggaran** - Jumlah semua data yang tercatat
- **Rata-rata Poin** - Nilai tengah semua pelanggaran
- **Poin Tertinggi** - Nilai maksimal yang pernah dicatat
- **Pie Chart** - Distribusi pelanggaran per zona (%)
- **Bar Chart** - Jumlah pelanggaran per masa waktu

### **Q12: Grafik tidak muncul atau kosong?**
**A:** 
- Pastikan ada data di sistem (minimal 1 perhitungan)
- Klik tombol **🔄 Refresh Dashboard**
- Jika masih kosong, coba hitung pelanggaran baru dulu

### **Q13: Bagaimana cara analisa zona bermasalah?**
**A:** 
1. Lihat **Pie Chart** di Dashboard
2. Zona dengan persentase terbesar = zona dengan pelanggaran terbanyak
3. Fokuskan pengawasan/training ke zona tersebut

---

## ⚙️ **PENGATURAN & KONFIGURASI**

### **Q14: Bagaimana cara mengubah Max Point?**
**A:**
1. Buka tab **⚙️ Pengaturan**
2. Di bagian "🎯 Nilai Max Point", ubah angka di spinbox
3. Klik **💾 Simpan Pengaturan**
4. Restart aplikasi

### **Q15: Bagaimana cara menambah zona baru?**
**A:**
1. Di tab **⚙️ Pengaturan**, scroll ke "🗺️ Manajemen Zona"
2. Edit text area dengan format: `Nama Zona: [indeks1, indeks2, indeks3]`
3. Contoh: `Zona 4 (Mobile): [0.008, 0.012, 0.016]`
4. Klik **💾 Simpan Pengaturan**
5. Restart aplikasi

### **Q16: Bagaimana cara ubah masa waktu dan persentase?**
**A:**
1. Di "⏰ Pengaturan Masa Waktu", edit text area
2. Format: `Nama Periode: persentase`
3. Contoh: `0-6 bulan: 0.25`
4. Klik **💾 Simpan Pengaturan**
5. Restart aplikasi

### **Q17: Pengaturan tidak tersimpan?**
**A:**
- Pastikan format input benar (lihat hint di bawah text area)
- Cek file `config.json` tidak read-only
- Tutup aplikasi dengan benar (jangan force close)
- Jalankan sebagai Administrator jika perlu

---

## 🔧 **TROUBLESHOOTING**

### **Q18: Aplikasi lambat atau hang?**
**A:**
- Restart aplikasi
- Hapus folder `__pycache__` di semua direktori
- Jika data terlalu banyak (>1000 entries), coba export dan backup lalu hapus data lama

### **Q19: Data hilang atau kosong?**
**A:**
- Cek file `data/data.json` ada dan tidak kosong
- Klik **🔄 Refresh** di tab Riwayat
- Restore dari backup jika ada

### **Q20: Export Excel gagal?**
**A:**
```bash
# Reinstall pandas dan openpyxl
pip uninstall pandas openpyxl
pip install pandas openpyxl
```

### **Q21: Grafik tidak tampil?**
**A:**
```bash
# Reinstall matplotlib
pip install --force-reinstall matplotlib
```

### **Q22: Error "AttributeError" atau "TclError"?**
**A:** Error ini sudah diperbaiki di versi terbaru. Pastikan menggunakan file terbaru dan restart aplikasi.

---

## 📈 **TIPS & BEST PRACTICES**

### **Q23: Tips untuk penggunaan efektif?**
**A:**
- **Isi metadata lengkap** (nama, lokasi, keterangan) untuk laporan yang informatif
- **Export rutin** untuk backup data
- **Gunakan dashboard** untuk analisa tren dan pola
- **Update pengaturan** sesuai kebijakan perusahaan terbaru

### **Q24: Bagaimana cara backup data?**
**A:**
1. **Manual:** Copy folder `data/` dan file `config.json`
2. **Export:** Gunakan fitur Export Excel secara rutin
3. **Otomatis:** Setup script untuk copy file secara berkala

### **Q25: Format laporan untuk atasan?**
**A:**
1. Export ke Excel dari tab Riwayat
2. File Excel sudah ter-format rapi dengan header Indonesia
3. Tambahkan analisa dari Dashboard (screenshot grafik)
4. Siap dipresentasikan atau dikirim email

---

## 🔄 **UPDATE & MAINTENANCE**

### **Q26: Bagaimana cara update aplikasi?**
**A:**
1. Backup data (`data/` dan `config.json`)
2. Download versi terbaru
3. Replace file aplikasi
4. Restore data dari backup
5. Test semua fitur

### **Q27: Berapa lama data disimpan?**
**A:** Data disimpan permanen di `data/data.json`. Untuk performa optimal, disarankan export dan archive data lama secara berkala (setiap 6-12 bulan).

---

## 📞 **SUPPORT & BANTUAN**

### **Q28: Di mana mencari bantuan lebih lanjut?**
**A:**
- 📚 **PANDUAN.md** - User guide step-by-step
- 📚 **README.md** - Dokumentasi teknis lengkap
- 🐛 **ERROR_LOG.md** - Solusi error umum
- 🧪 **Test Scripts** - Jalankan `test_app.py` untuk diagnostic

### **Q29: Cara melaporkan bug atau request fitur?**
**A:**
1. Catat error message lengkap
2. Screenshot jika perlu
3. Jelaskan langkah yang menyebabkan error
4. Sertakan informasi sistem (Windows version, Python version)

### **Q30: Aplikasi open source?**
**A:** Aplikasi ini dikembangkan khusus untuk manajemen pelanggaran. Source code tersedia untuk review dan customization sesuai kebutuhan perusahaan.

---

## 📊 **STATISTIK PENGGUNAAN**

### **Q31: Berapa kapasitas maksimal data?**
**A:**
- **Teori:** Tidak terbatas (JSON-based storage)
- **Praktis:** Optimal untuk 1000-5000 entries
- **Performa:** Mulai lambat di atas 10,000 entries
- **Solusi:** Export dan archive data lama secara berkala

### **Q32: Aplikasi bisa digunakan multi-user?**
**A:** Saat ini single-user. Untuk multi-user, perlu setup file sharing atau database terpusat (roadmap versi 3.0).

---

## 🎯 **RUMUS & KALKULASI**

### **Q33: Bagaimana rumus perhitungan poin?**
**A:**
```
Poin Pelanggaran = Indeks × Max Point × Persentase Waktu
```

**Contoh:**
- Zona: Zona 1 (Repeater)
- Indeks: 0.015
- Masa Waktu: 0–12 bulan (33%)
- Max Point: 7000

**Hasil:** `0.015 × 7000 × 0.33 = 34.65 poin`

### **Q34: Apa arti setiap parameter?**
**A:**
- **Zona:** Area/kategori pelanggaran
- **Indeks:** Tingkat severity (rendah/sedang/tinggi)
- **Masa Waktu:** Durasi sejak pelanggaran terakhir
- **Max Point:** Batas maksimum poin pelanggaran

---

## 🔒 **KEAMANAN & PRIVACY**

### **Q35: Apakah data aman?**
**A:**
- Data disimpan lokal di komputer (tidak dikirim ke server)
- File JSON dapat dienkripsi jika diperlukan
- Backup rutin disarankan untuk keamanan data

### **Q36: Apakah ada log aktivitas?**
**A:** Saat ini belum ada log aktivitas. Semua tindakan (hapus, edit) langsung mengubah data. Backup rutin sangat disarankan.

---

## 📝 **COPYRIGHT & LISENSI**

**© 2025 @Alpian - All Rights Reserved**

Aplikasi Kalkulator Pelanggaran dikembangkan oleh **@Alpian**. Semua hak cipta dilindungi. Penggunaan untuk keperluan komersial memerlukan izin tertulis.

---

**Last Updated:** November 20, 2025  
**Version:** 2.0  
**Total FAQ:** 36 pertanyaan

**Untuk pertanyaan lain yang tidak ada di FAQ, silakan merujuk ke dokumentasi lengkap atau hubungi support.**
