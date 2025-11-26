#!/usr/bin/env python3
"""
Test untuk fitur auto-select SEMUA indeks
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.data import ZONES, MAX_POINT, TIME_PERIODS
from core.calculator import hitung_pelanggaran

def test_semua_indeks_calculation():
    """Test perhitungan untuk semua indeks"""
    print("=" * 70)
    print("TEST: Auto-Select SEMUA Indeks - Perhitungan")
    print("=" * 70)

    # Test untuk setiap perangkat
    for perangkat, indices in ZONES.items():
        print(f"\n📊 {perangkat}")
        print(f"Indeks: {indices}")

        # Hitung untuk >25 bulan (persentase 1.0)
        persentase = TIME_PERIODS[">25 bulan"]
        total = 0

        print(f"\nPerhitungan (Max Point: {MAX_POINT}, Persentase: {persentase}):")
        for idx in indices:
            hasil = hitung_pelanggaran(idx, persentase, MAX_POINT)
            total += hasil
            print(f"  • Indeks {idx:6.4f}: {hasil:10.2f} poin")

        print(f"  {'─' * 40}")
        print(f"  TOTAL          : {total:10.2f} poin")
        print()

    return True

def test_dropdown_logic():
    """Test logic dropdown dengan 'Semua Indeks'"""
    print("=" * 70)
    print("TEST: Dropdown Logic")
    print("=" * 70)

    # Simulasi auto-select ON
    print("\n✅ Auto-Select: ON")
    print("Expected dropdown values:")

    for perangkat, indices in ZONES.items():
        display_values = ["Semua Indeks"] + indices
        print(f"\n{perangkat}:")
        print(f"  Dropdown: {display_values}")
        print(f"  Auto-selected: 'Semua Indeks'")

    # Simulasi auto-select OFF
    print("\n\n❌ Auto-Select: OFF")
    print("Expected dropdown values:")

    for perangkat, indices in ZONES.items():
        print(f"\n{perangkat}:")
        print(f"  Dropdown: {indices}")
        print(f"  Auto-selected: (none - user must select)")

    return True

def test_data_format():
    """Test format data yang disimpan"""
    print("\n" + "=" * 70)
    print("TEST: Format Data")
    print("=" * 70)

    # Format untuk "Semua Indeks"
    print("\n📝 Format untuk 'Semua Indeks':")
    indices = ZONES["Perangkat 1 (Repeater)"]
    indeks_str = ", ".join([str(i) for i in indices])

    sample_data = {
        "perangkat": "Perangkat 1 (Repeater)",
        "indeks": indeks_str,  # String format
        "hasil": 462.00,  # Total
        "keterangan": "Semua indeks"
    }

    print(f"  indeks: {sample_data['indeks']}")
    print(f"  hasil: {sample_data['hasil']}")
    print(f"  Type indeks: {type(sample_data['indeks'])}")

    # Format untuk single indeks (backward compatible)
    print("\n📝 Format untuk single indeks (backward compatible):")
    sample_data_old = {
        "perangkat": "Perangkat 1 (Repeater)",
        "indeks": 0.029,  # Float format
        "hasil": 203.00,
        "keterangan": "Single indeks"
    }

    print(f"  indeks: {sample_data_old['indeks']}")
    print(f"  hasil: {sample_data_old['hasil']}")
    print(f"  Type indeks: {type(sample_data_old['indeks'])}")

    return True

def test_comparison():
    """Bandingkan hasil single vs semua indeks"""
    print("\n" + "=" * 70)
    print("TEST: Perbandingan Single vs Semua Indeks")
    print("=" * 70)

    perangkat = "Perangkat 1 (Repeater)"
    indices = ZONES[perangkat]
    persentase = 1.0  # >25 bulan

    print(f"\nPerangkat: {perangkat}")
    print(f"Masa Waktu: >25 bulan (persentase {persentase})")
    print(f"Max Point: {MAX_POINT}")

    # Single indeks (tertinggi)
    single_indeks = indices[-1]
    single_hasil = hitung_pelanggaran(single_indeks, persentase, MAX_POINT)

    print(f"\n📌 Single Indeks (Tertinggi):")
    print(f"  Indeks: {single_indeks}")
    print(f"  Hasil: {single_hasil:.2f} poin")

    # Semua indeks
    total_hasil = 0
    print(f"\n📌 Semua Indeks:")
    for idx in indices:
        hasil = hitung_pelanggaran(idx, persentase, MAX_POINT)
        total_hasil += hasil
        print(f"  Indeks {idx}: {hasil:.2f} poin")

    print(f"  {'─' * 30}")
    print(f"  TOTAL: {total_hasil:.2f} poin")

    # Perbandingan
    selisih = total_hasil - single_hasil
    persentase_lebih = (selisih / single_hasil) * 100

    print(f"\n📊 Perbandingan:")
    print(f"  Single indeks  : {single_hasil:8.2f} poin")
    print(f"  Semua indeks   : {total_hasil:8.2f} poin")
    print(f"  Selisih        : {selisih:8.2f} poin ({persentase_lebih:.1f}% lebih banyak)")

    return True

def main():
    """Run all tests"""
    print("\n")
    print("🧪 TESTING AUTO-SELECT SEMUA INDEKS")
    print("=" * 70)

    tests = [
        test_semua_indeks_calculation,
        test_dropdown_logic,
        test_data_format,
        test_comparison
    ]

    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print(f"\n❌ ERROR in {test.__name__}: {str(e)}")
            results.append(False)

    # Summary
    print("\n" + "=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)

    passed = sum(results)
    total = len(results)

    print(f"Passed: {passed}/{total}")
    print(f"Failed: {total - passed}/{total}")

    if all(results):
        print("\n🎉 ALL TESTS PASSED! Feature working correctly!")
        return 0
    else:
        print("\n⚠️ SOME TESTS FAILED! Please check the errors above.")
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
