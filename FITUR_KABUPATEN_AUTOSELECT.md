# Fitur Baru: Kabupaten/Kota & Auto-Select Indeks

## Tanggal: 26 November 2025

## Fitur yang Ditambahkan:

### 1. Dropdown Kabupaten/Kota
**Lokasi:** Tab Kalkulator > Data Perhitungan (di atas dropdown Perangkat)

**Daftar Kabupaten/Kota:**
- Kabupaten Berau
- Kabupaten Kutai Barat
- Kabupaten Kutai Kartanegara
- Kabupaten Kutai Timur
- Kabupaten Mahakam Ulu
- Kabupaten Paser
- Kabupaten Penajam Paser Utara
- Kota Balikpapan
- Kota Bontang
- Kota Samarinda

**Fungsi:**
- User dapat memilih kabupaten/kota tempat pelanggaran terjadi
- Data kabupaten/kota akan tersimpan dalam riwayat
- Data kabupaten/kota akan ditampilkan di tabel riwayat
- Data kabupaten/kota akan diekspor ke Excel

### 2. Auto-Select Semua Indeks (Indeks Tertinggi)
**Cara Kerja:**
- Ketika user memilih **Perangkat 1 (Repeater)**, indeks tertinggi (0.029) akan otomatis terpilih
- Fitur ini hanya berlaku untuk Perangkat 1
- Untuk Perangkat 2 dan 3, user tetap harus memilih indeks secara manual

**Pengaturan:**
- Buka Tab **⚙️ Pengaturan**
- Scroll ke bagian **🎛️ Pengaturan Auto-Select**
- Centang/uncheck checkbox: "Aktifkan auto-select semua indeks (tertinggi) saat memilih Perangkat 1"
- Klik **💾 Simpan Pengaturan**
- Fitur akan langsung aktif tanpa perlu restart

### 3. Update Tabel Riwayat
**Kolom Baru:**
- Kolom "Kabupaten/Kota" ditambahkan antara kolom "Lokasi/Site ID" dan "Perangkat"
- Lebar kolom: 180px (dapat diresize)

**Urutan Kolom:**
1. No
2. Tanggal & Waktu
3. Nama Pelanggar
4. Lokasi/Site ID
5. **Kabupaten/Kota** (BARU)
6. Perangkat
7. Indeks
8. Masa Waktu
9. Poin
10. Keterangan

### 4. Update Export Excel
**Kolom Export:**
- Kolom "Kabupaten/Kota" ditambahkan ke export Excel
- Format tetap rapi dengan auto-adjust column width

### 5. Update Pencarian/Filter
**Fitur Pencarian:**
- Pencarian di tab Riwayat sekarang juga mencari di kolom Kabupaten/Kota
- Ketik nama kabupaten/kota di kotak pencarian untuk filter data

## File yang Dimodifikasi:

1. **config.json**
   - Ditambahkan: `kabupaten_kota` array
   - Ditambahkan: `auto_select_all_indices` boolean

2. **core/data.py**
   - Ditambahkan: `KABUPATEN_KOTA` variable
   - Ditambahkan: `AUTO_SELECT_ALL_INDICES` variable
   - Update: `load_config()` dengan default values baru
   - Update: `reload_config()` untuk reload kabupaten dan auto-select

3. **ui/window.py**
   - Ditambahkan: `self.selected_kabupaten` variable
   - Ditambahkan: `self.auto_select_enabled` variable
   - Ditambahkan: Dropdown Kabupaten/Kota di kalkulator
   - Update: `on_zone_change()` dengan logika auto-select
   - Update: `save_data()` untuk menyimpan kabupaten
   - Update: History tree columns (tambah kabupaten)
   - Update: `refresh_history()` untuk display kabupaten
   - Update: `filter_history()` untuk search kabupaten
   - Update: `sort_column()` untuk display kabupaten
   - Update: `reset_form()` untuk reset kabupaten
   - Ditambahkan: Checkbox auto-select di settings tab
   - Update: `save_settings()` untuk save auto-select setting
   - Update: `reset_settings()` dengan default values baru

4. **core/export.py**
   - Update: `column_order` (tambah kabupaten_kota)
   - Update: `column_names` mapping (tambah Kabupaten/Kota)

## Cara Penggunaan:

### Menggunakan Auto-Select:
1. Buka tab **⚙️ Pengaturan**
2. Pastikan checkbox "Aktifkan auto-select..." tercentang
3. Klik **💾 Simpan Pengaturan**
4. Kembali ke tab **📊 Kalkulator**
5. Pilih Kabupaten/Kota (opsional)
6. Pilih **Perangkat 1 (Repeater)**
7. Indeks 0.029 akan otomatis terpilih
8. Lanjutkan dengan memilih Masa Waktu dan Hitung

### Menonaktifkan Auto-Select:
1. Buka tab **⚙️ Pengaturan**
2. Uncheck checkbox "Aktifkan auto-select..."
3. Klik **💾 Simpan Pengaturan**
4. Sekarang user harus memilih indeks secara manual untuk semua perangkat

## Testing:
✅ Aplikasi berjalan tanpa error
✅ Dropdown Kabupaten/Kota muncul di kalkulator
✅ Auto-select indeks tertinggi untuk Perangkat 1
✅ Setting auto-select dapat diubah di pengaturan
✅ Data kabupaten tersimpan di riwayat
✅ Kolom kabupaten muncul di tabel riwayat
✅ Export Excel include kabupaten
✅ Filter/search include kabupaten

## Catatan:
- Data kabupaten/kota bersifat opsional (tidak wajib diisi)
- Jika tidak dipilih, akan tersimpan sebagai "-"
- Fitur auto-select hanya untuk Perangkat 1 (Repeater)
- Setting auto-select tersimpan di config.json dan persisten
