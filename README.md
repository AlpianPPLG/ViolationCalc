# 🧮 Kalkulator Pelanggaran - Sistem Manajemen Lengkap

Aplikasi desktop untuk menghitung dan mengelola poin pelanggaran dengan fitur manajemen data lengkap, visualisasi, dan ekspor laporan.

## ✨ Fitur Utama

### 1. 📊 Tab Kalkulator
- Input data pelanggar lengkap (Nama, Lokasi/Site ID, Keterangan)
- Perhitungan poin pelanggaran berdasarkan zona, indeks, dan masa waktu
- Interface yang user-friendly dengan validasi input
- Otomatis menyimpan riwayat perhitungan

### 2. 📋 Tab Riwayat & Manajemen Data
- **Tabel Riwayat Lengkap**: Menampilkan semua perhitungan yang pernah dilakukan
- **Pencarian & Filter**: Cari data berdasarkan tanggal, nama, lokasi, atau zona
- **Sort Data**: Klik header kolom untuk mengurutkan data
- **Hapus Data**: Hapus data yang salah atau tidak diperlukan
- **Export Excel**: Ekspor semua data ke file Excel (.xlsx) dengan format rapi

### 3. 📈 Tab Dashboard
- **Statistik Real-time**:
  - Total jumlah pelanggaran
  - Rata-rata poin pelanggaran
  - Poin pelanggaran tertinggi
- **Visualisasi Grafik**:
  - Pie Chart: Distribusi pelanggaran per zona
  - Bar Chart: Distribusi berdasarkan masa waktu
- Auto-refresh untuk data terkini

### 4. ⚙️ Tab Pengaturan
- **Edit Max Point**: Ubah nilai maksimum poin sesuai kebijakan perusahaan
- **Kelola Zona**: Tambah/edit zona dan nilai indeks
- **Atur Masa Waktu**: Ubah periode waktu dan persentasenya
- **Reset ke Default**: Kembalikan semua pengaturan ke nilai awal
- Semua perubahan disimpan di `config.json`

### 5. ❓ Tab Bantuan
- **Panduan Cepat**: Tutorial step-by-step untuk semua fitur
- **FAQ**: Pertanyaan umum dengan solusi lengkap (8 items)
- **Tentang**: Informasi aplikasi, versi, tech stack, dan copyright
- In-app help tanpa perlu keluar aplikasi

### 6. 🚪 Exit Confirmation
- **Konfirmasi Keluar**: Dialog konfirmasi saat menutup aplikasi
- **Menu Bar Profesional**: Menu File dan Bantuan dengan navigasi lengkap
- **Data Protection**: Warning tentang data yang belum disimpan
- **Consistent Behavior**: Konfirmasi muncul dari tombol X atau menu Keluar

## 🚀 Instalasi

### Persyaratan
- Python 3.8 atau lebih baru
- pip (Python package manager)

### Langkah Instalasi

1. Clone atau download repository ini:
```bash
git clone <repository-url>
cd kalkulator-pelanggaran
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Jalankan aplikasi:
```bash
python main.py
```

## 📦 Dependencies

- **ttkbootstrap**: Modern theme untuk interface Tkinter
- **pandas**: Manipulasi data dan ekspor Excel
- **openpyxl**: Engine untuk membuat file Excel
- **matplotlib**: Visualisasi grafik dan chart

## 📁 Struktur Project

```
kalkulator-pelanggaran/
├── main.py                 # Entry point aplikasi
├── config.json            # File konfigurasi (max_point, zones, time_periods)
├── requirements.txt       # Python dependencies
├── README.md             # Dokumentasi
├── core/                 # Core logic
│   ├── calculator.py    # Fungsi perhitungan
│   ├── data.py          # Data management & config loader
│   └── export.py        # Ekspor ke Excel
├── ui/                   # User Interface
│   └── window.py        # Main window dengan semua tabs
├── data/                 # Data storage
│   └── data.json        # Riwayat perhitungan
└── exports/              # Folder hasil ekspor Excel (auto-created)
```

## 🎯 Cara Penggunaan

### Menghitung Pelanggaran Baru

1. Buka tab **Kalkulator**
2. Isi data pelanggar:
   - Nama Pelanggar (opsional)
   - Lokasi/Site ID (opsional)
   - Keterangan (opsional)
3. Pilih:
   - Zona pelanggaran
   - Indeks (otomatis muncul setelah pilih zona)
   - Masa waktu
4. Klik tombol **Hitung**
5. Hasil akan muncul dan otomatis tersimpan

### Melihat Riwayat

1. Buka tab **Riwayat**
2. Gunakan kotak pencarian untuk filter data
3. Klik header kolom untuk mengurutkan
4. Pilih data dan klik **Hapus Terpilih** untuk menghapus
5. Klik **Export Excel** untuk mengekspor semua data

### Ekspor ke Excel

1. Di tab Riwayat, klik tombol **Export Excel**
2. File akan otomatis dibuat di folder `exports/`
3. Nama file: `Laporan_Pelanggaran_YYYYMMDD_HHMMSS.xlsx`
4. File berisi semua data dengan format tabel rapi

### Mengubah Pengaturan

1. Buka tab **Pengaturan**
2. Ubah Max Point dengan spinbox
3. Edit zona atau masa waktu di text area:
   - Format zona: `Nama Zona: [indeks1, indeks2, indeks3]`
   - Format waktu: `Nama Periode: persentase`
4. Klik **Simpan Pengaturan**
5. Restart aplikasi untuk menerapkan perubahan

### Melihat Dashboard

1. Buka tab **Dashboard**
2. Lihat statistik di bagian atas
3. Analisa grafik distribusi:
   - Zona mana yang paling sering melanggar
   - Pola masa waktu pelanggaran
4. Klik **Refresh Dashboard** untuk update data terbaru

## 🔧 Konfigurasi

File `config.json` menyimpan pengaturan aplikasi:

```json
{
    "max_point": 7000,
    "zones": {
        "Zona 1 (Repeater)": [0.015, 0.022, 0.029],
        "Zona 2 (Base Station)": [0.010, 0.014, 0.019],
        "Zona 3 (HT)": [0.0009, 0.0012, 0.0015]
    },
    "time_periods": {
        "0–12 bulan": 0.33,
        "13–24 bulan": 0.67,
        ">25 bulan": 1.00
    }
}
```

## 📊 Format Data

Data disimpan di `data/data.json` dengan struktur:

```json
{
    "timestamp": "2025-11-20 10:16:49",
    "nama_pelanggar": "John Doe",
    "lokasi": "Site-001",
    "zona": "Zona 1 (Repeater)",
    "indeks": 0.015,
    "masa_waktu": "0–12 bulan",
    "persentase": 0.33,
    "max_point": 7000,
    "hasil": 34.65,
    "keterangan": "Pelanggaran pertama"
}
```

## 🎨 Theme

Aplikasi menggunakan theme **darkly** dari ttkbootstrap. Untuk mengubah theme, edit di `ui/window.py`:

```python
super().__init__(themename="darkly")  # Ubah ke: "flatly", "cosmo", "litera", dll
```

## 🐛 Troubleshooting

### Error Import ttkbootstrap
```bash
pip install --upgrade ttkbootstrap
```

### Error pandas atau openpyxl
```bash
pip install --upgrade pandas openpyxl
```

### Error matplotlib
```bash
pip install --upgrade matplotlib
```

### Data tidak muncul
- Pastikan file `data/data.json` ada dan valid JSON
- Klik tombol **Refresh** di tab Riwayat

### Pengaturan tidak tersimpan
- Pastikan file `config.json` tidak read-only
- Pastikan format JSON valid

## 📝 Catatan Pengembangan

### Rumus Perhitungan
```
Poin Pelanggaran = Indeks × Max Point × Persentase Waktu
```

### Contoh Perhitungan
- Zona: Zona 1 (Repeater)
- Indeks: 0.015
- Masa Waktu: 0–12 bulan (33%)
- Max Point: 7000

```
Hasil = 0.015 × 7000 × 0.33 = 34.65 poin
```

## 🔐 Lisensi

© 2025 Kalkulator Pelanggaran App

## 👨‍💻 Kontributor

Dikembangkan dengan ❤️ untuk sistem manajemen pelanggaran yang lebih baik.

## 📞 Support

Jika ada pertanyaan atau menemukan bug, silakan buat issue di repository ini.

---

## 📄 Copyright & License

**© 2025 @Alpian - All Rights Reserved**

Aplikasi Kalkulator Pelanggaran dikembangkan oleh **@Alpian**.  
Semua hak cipta dilindungi. Penggunaan untuk keperluan komersial memerlukan izin tertulis.

---

**Happy Calculating! 🎉**

