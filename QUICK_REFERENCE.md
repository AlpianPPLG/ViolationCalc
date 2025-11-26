# Quick Reference - Fitur Kabupaten & Auto-Select

## 🚀 Quick Commands

```bash
# Run aplikasi
python main.py

# Test semua fitur
python test_kabupaten_autoselect.py

# Migration data (jika diperlukan)
python migrate_add_kabupaten.py
```

## 📝 3 Fitur Baru

### 1. Dropdown Kabupaten/Kota
- **Lokasi:** Tab Kalkulator, di atas dropdown Perangkat
- **Jumlah:** 10 pilihan kabupaten/kota Kalimantan Timur
- **Data:** Tersimpan di riwayat dan diekspor

### 2. Auto-Select Indeks
- **Trigger:** Saat pilih Perangkat 1 (Repeater)
- **Action:** Indeks tertinggi (0.029) otomatis terpilih
- **Note:** Hanya untuk Perangkat 1

### 3. Setting Auto-Select
- **Lokasi:** Tab Pengaturan > Pengaturan Auto-Select
- **Type:** Checkbox (centang = aktif, uncheck = nonaktif)
- **Persistent:** Setting tersimpan di config.json

## 🎯 Cara Pakai

### Pakai Auto-Select (Default ON)
1. Pilih kabupaten/kota (opsional)
2. Pilih Perangkat 1
3. Indeks 0.029 otomatis terpilih ✨
4. Pilih masa waktu → Hitung

### Nonaktifkan Auto-Select
1. Buka Tab Pengaturan
2. Uncheck: "Aktifkan auto-select..."
3. Simpan Pengaturan
4. Sekarang harus pilih indeks manual

## 📊 10 Kabupaten/Kota

1. Kabupaten Berau
2. Kabupaten Kutai Barat
3. Kabupaten Kutai Kartanegara
4. Kabupaten Kutai Timur
5. Kabupaten Mahakam Ulu
6. Kabupaten Paser
7. Kabupaten Penajam Paser Utara
8. Kota Balikpapan
9. Kota Bontang
10. Kota Samarinda

## ✅ Status

- Tests: 5/5 PASSED ✅
- Migration: 12 entries updated ✅
- Errors: ZERO ✅
- Status: PRODUCTION READY ✅

## 📚 Dokumentasi Lengkap

- `README_IMPLEMENTASI.md` - Panduan lengkap
- `IMPLEMENTASI_SUMMARY_KABUPATEN.md` - Summary detail
- `FITUR_KABUPATEN_AUTOSELECT.md` - Dokumentasi fitur

---
@Alpian - 26 Nov 2025 - v2.0
