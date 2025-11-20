# 🎯 QUICK START GUIDE

## Instalasi & Jalankan

```bash
# 1. Install dependencies
pip install ttkbootstrap pandas openpyxl matplotlib

# 2. Jalankan aplikasi
python main.py

# 3. Atau gunakan test script (dengan sample data)
python test_app.py
```

## 5 Fitur Utama yang Sudah Jadi ✅

### 1. 📋 Tab Riwayat
- Lihat semua data dalam tabel
- Cari dengan search box
- Sort (klik header kolom)
- Hapus data (multi-select)

### 2. 📝 Input Metadata
Di tab Kalkulator, ada field baru:
- Nama Pelanggar
- Lokasi/Site ID
- Keterangan

### 3. 📊 Export Excel
- Tombol "Export Excel" di tab Riwayat
- File otomatis tersimpan di folder `exports/`

### 4. 📈 Dashboard
- Statistik: Total, Rata-rata, Tertinggi
- Pie Chart: Distribusi zona
- Bar Chart: Distribusi waktu

### 5. ⚙️ Pengaturan
- Ubah Max Point
- Edit Zona & Indeks
- Edit Masa Waktu & Persentase
- Simpan/Reset

## Struktur Tab

```
┌─────────────────────────────────────────┐
│  📊 Kalkulator  │ 📋 Riwayat │ 📈 Dashboard │ ⚙️ Pengaturan  │
├─────────────────────────────────────────┤
│                                         │
│  [Konten Tab yang Aktif]               │
│                                         │
└─────────────────────────────────────────┘
```

## File Penting

```
📄 main.py           → Jalankan ini
📄 test_app.py       → Testing & demo
📄 config.json       → Konfigurasi
📁 data/data.json    → Riwayat data
📁 exports/          → Hasil export Excel
```

## Dokumentasi Lengkap

- **README.md** - Dokumentasi teknis
- **PANDUAN.md** - Tutorial lengkap
- **CHANGELOG.md** - Version history
- **IMPLEMENTATION_SUMMARY.md** - Detail implementasi

## Troubleshooting

**Error saat install?**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Aplikasi tidak muncul?**
- Cek apakah semua library terinstall
- Jalankan: `python test_app.py` untuk diagnostic

**Data hilang?**
- Cek folder `data/data.json`
- Klik tombol Refresh di tab Riwayat

## Tips Cepat

💡 **Untuk perhitungan baru:**
Tab Kalkulator → Isi form → Hitung

💡 **Untuk lihat riwayat:**
Tab Riwayat → Gunakan search box

💡 **Untuk export:**
Tab Riwayat → Export Excel

💡 **Untuk analisa:**
Tab Dashboard → Lihat grafik

💡 **Untuk ubah setting:**
Tab Pengaturan → Edit → Simpan → Restart

---

**Selamat menggunakan! 🎉**

