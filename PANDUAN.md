# 🎯 Panduan Singkat Kalkulator Pelanggaran

## 🚀 Quick Start

1. **Install Dependencies**
   ```bash
   pip install ttkbootstrap pandas openpyxl matplotlib
   ```

2. **Jalankan Aplikasi**
   ```bash
   python main.py
   ```

## 📚 Fitur per Tab

### Tab 1: Kalkulator 📊
**Untuk menghitung poin pelanggaran baru**

✅ Yang harus dilakukan:
1. Isi data pelanggar (Nama, Lokasi, Keterangan) - opsional
2. Pilih Zona
3. Pilih Indeks (muncul otomatis setelah pilih zona)
4. Pilih Masa Waktu
5. Klik "Hitung"

💾 Data otomatis tersimpan ke riwayat

---

### Tab 2: Riwayat 📋
**Untuk melihat dan mengelola data lama**

🔍 **Fitur Pencarian:**
- Ketik di kotak pencarian untuk filter data
- Cari berdasarkan: tanggal, nama, lokasi, zona, atau keterangan

📊 **Sort Data:**
- Klik "Tanggal & Waktu" untuk urutkan berdasarkan waktu
- Klik "Poin" untuk urutkan berdasarkan nilai

🗑️ **Hapus Data:**
1. Klik data yang ingin dihapus (hold Ctrl untuk pilih banyak)
2. Klik tombol "Hapus Terpilih"
3. Konfirmasi penghapusan

📁 **Export ke Excel:**
1. Klik tombol "Export Excel"
2. File akan disimpan di folder `exports/`
3. Buka langsung dari notifikasi

---

### Tab 3: Dashboard 📈
**Untuk melihat statistik dan grafik**

📊 **Statistik yang ditampilkan:**
- Total Pelanggaran: Jumlah semua data
- Rata-rata Poin: Nilai tengah semua pelanggaran
- Poin Tertinggi: Nilai maksimal yang pernah dicatat

📉 **Grafik:**
- **Pie Chart (Kiri):** Persentase pelanggaran per zona
- **Bar Chart (Kanan):** Jumlah pelanggaran per masa waktu

🔄 Klik "Refresh Dashboard" untuk update data terbaru

---

### Tab 4: Pengaturan ⚙️
**Untuk mengubah konfigurasi sistem**

⚙️ **Apa yang bisa diubah:**

1. **Max Point**
   - Ubah nilai maksimum menggunakan spinbox
   - Default: 7000

2. **Zona & Indeks**
   - Edit di text area
   - Format: `Nama Zona: [indeks1, indeks2, indeks3]`
   - Contoh: `Zona 1 (Repeater): [0.015, 0.022, 0.029]`

3. **Masa Waktu & Persentase**
   - Edit di text area
   - Format: `Nama Periode: persentase`
   - Contoh: `0–12 bulan: 0.33`

💾 **Cara Simpan:**
1. Ubah nilai yang diinginkan
2. Klik "Simpan Pengaturan"
3. Restart aplikasi untuk menerapkan

🔄 **Reset Default:**
- Klik "Reset ke Default" untuk kembalikan semua pengaturan awal

---

## 💡 Tips & Trik

### ✨ Tips Efisiensi
- **Metadata tidak wajib**, tapi sangat membantu untuk laporan lengkap
- **Export Excel rutin** untuk backup data
- **Gunakan pencarian** di tab Riwayat untuk cari data spesifik
- **Lihat Dashboard** untuk analisa pola pelanggaran

### ⚠️ Hal yang Perlu Diperhatikan
1. **Zona harus dipilih dulu** sebelum Indeks bisa dipilih
2. **Semua field perhitungan wajib** diisi sebelum hitung
3. **Restart aplikasi** setelah ubah pengaturan
4. **Backup file config.json** sebelum edit manual

### 🔥 Shortcut Keyboard
- **Tab**: Pindah antar field input
- **Enter**: (di form) Lanjut ke field berikutnya
- **Ctrl + Click**: Pilih multiple data di tabel riwayat
- **Shift + Click**: Pilih range data di tabel

---

## 📊 Contoh Skenario Penggunaan

### Skenario 1: Pencatatan Pelanggaran Baru
```
1. Buka tab "Kalkulator"
2. Isi:
   - Nama: "Ahmad Ridwan"
   - Lokasi: "Site-Jakarta-01"
   - Zona: "Zona 1 (Repeater)"
   - Indeks: 0.015
   - Masa Waktu: "0–12 bulan"
   - Keterangan: "Pelanggaran pertama bulan ini"
3. Klik "Hitung"
4. Hasil: 34.65 poin ✅
```

### Skenario 2: Membuat Laporan Bulanan
```
1. Buka tab "Riwayat"
2. Ketik "2025-11" di pencarian (untuk November 2025)
3. Review data yang muncul
4. Klik "Export Excel"
5. File siap dikirim ke atasan 📧
```

### Skenario 3: Analisa Zona Bermasalah
```
1. Buka tab "Dashboard"
2. Lihat Pie Chart "Distribusi per Zona"
3. Zona dengan persentase terbesar = zona bermasalah
4. Fokus pengawasan ke zona tersebut 🎯
```

### Skenario 4: Update Kebijakan Perusahaan
```
1. Perusahaan ubah Max Point dari 7000 → 8000
2. Buka tab "Pengaturan"
3. Ubah Max Point jadi 8000
4. Klik "Simpan Pengaturan"
5. Restart aplikasi
6. Perhitungan baru pakai nilai 8000 ✨
```

---

## 🐛 Problem Solving

### Problem: Aplikasi tidak bisa dibuka
**Solusi:**
```bash
# Pastikan semua library terinstall
pip install --upgrade ttkbootstrap pandas openpyxl matplotlib

# Coba jalankan lagi
python main.py
```

### Problem: Data riwayat kosong
**Solusi:**
1. Pastikan folder `data/` ada
2. Pastikan file `data/data.json` ada
3. Klik tombol "Refresh" di tab Riwayat
4. Coba hitung pelanggaran baru dulu

### Problem: Export Excel gagal
**Solusi:**
```bash
# Install ulang pandas dan openpyxl
pip install --force-reinstall pandas openpyxl
```

### Problem: Grafik tidak muncul
**Solusi:**
```bash
# Install ulang matplotlib
pip install --force-reinstall matplotlib
```

### Problem: Pengaturan tidak tersimpan
**Solusi:**
1. Pastikan file `config.json` tidak read-only
2. Cek format JSON yang diinput (harus valid)
3. Tutup aplikasi dengan benar (jangan force close)

---

## 📞 Kontak & Dukungan

Jika ada pertanyaan atau kendala:
1. Cek dulu panduan ini
2. Lihat README.md untuk dokumentasi lengkap
3. Buat issue di repository (jika ada)

---

**Semoga bermanfaat! 🎉**

*Update terakhir: November 2025*
