#!/usr/bin/env python3
"""
Quick test untuk memverifikasi fitur kabupaten dan auto-select
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.data import KABUPATEN_KOTA, AUTO_SELECT_ALL_INDICES, ZONES, load_config

def test_kabupaten_kota():
    """Test apakah kabupaten/kota sudah loaded"""
    print("=" * 60)
    print("TEST 1: Kabupaten/Kota")
    print("=" * 60)

    if not KABUPATEN_KOTA:
        print("❌ FAILED: KABUPATEN_KOTA is empty!")
        return False

    print(f"✅ PASSED: Found {len(KABUPATEN_KOTA)} kabupaten/kota")
    print("\nDaftar Kabupaten/Kota:")
    for i, kab in enumerate(KABUPATEN_KOTA, 1):
        print(f"  {i}. {kab}")

    expected_count = 10
    if len(KABUPATEN_KOTA) != expected_count:
        print(f"\n⚠️ WARNING: Expected {expected_count} items, got {len(KABUPATEN_KOTA)}")

    return True

def test_auto_select_setting():
    """Test apakah auto-select setting sudah loaded"""
    print("\n" + "=" * 60)
    print("TEST 2: Auto-Select Setting")
    print("=" * 60)

    print(f"Auto-Select Enabled: {AUTO_SELECT_ALL_INDICES}")
    print(f"Type: {type(AUTO_SELECT_ALL_INDICES)}")

    if not isinstance(AUTO_SELECT_ALL_INDICES, bool):
        print("❌ FAILED: AUTO_SELECT_ALL_INDICES is not boolean!")
        return False

    print("✅ PASSED: Auto-select setting loaded correctly")
    return True

def test_config_structure():
    """Test struktur config.json"""
    print("\n" + "=" * 60)
    print("TEST 3: Config Structure")
    print("=" * 60)

    config = load_config()

    required_keys = ['max_point', 'zones', 'time_periods', 'kabupaten_kota', 'auto_select_all_indices']

    print("Checking config keys:")
    all_passed = True
    for key in required_keys:
        if key in config:
            print(f"  ✅ {key}: Found")
        else:
            print(f"  ❌ {key}: Missing!")
            all_passed = False

    if not all_passed:
        print("\n❌ FAILED: Some required keys are missing!")
        return False

    print("\n✅ PASSED: All required config keys present")
    return True

def test_zones():
    """Test apakah perangkat sudah updated"""
    print("\n" + "=" * 60)
    print("TEST 4: Perangkat (Zones)")
    print("=" * 60)

    print(f"Found {len(ZONES)} perangkat:")
    for zone_name, indices in ZONES.items():
        print(f"  • {zone_name}: {indices}")

    # Check if using new naming
    perangkat_1_key = "Perangkat 1 (Repeater)"
    if perangkat_1_key not in ZONES:
        print(f"\n⚠️ WARNING: '{perangkat_1_key}' not found!")
        print("Available keys:", list(ZONES.keys()))
    else:
        print(f"\n✅ PASSED: New perangkat naming in use")

        # Check indices
        perangkat_1_indices = ZONES[perangkat_1_key]
        print(f"\nPerangkat 1 indices: {perangkat_1_indices}")
        print(f"Highest index (for auto-select): {perangkat_1_indices[-1]}")

    return True

def test_data_migration():
    """Test apakah data sudah memiliki field kabupaten_kota"""
    print("\n" + "=" * 60)
    print("TEST 5: Data Migration")
    print("=" * 60)

    import json
    data_file = "data/data.json"

    if not os.path.exists(data_file):
        print("⚠️ WARNING: data.json not found (might be empty)")
        return True

    with open(data_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    if not data:
        print("ℹ️ INFO: data.json is empty")
        return True

    print(f"Found {len(data)} data entries")

    # Check first entry
    first_entry = data[0]
    print("\nFirst entry fields:")
    for key in first_entry.keys():
        print(f"  • {key}")

    if "kabupaten_kota" not in first_entry:
        print("\n❌ FAILED: 'kabupaten_kota' field not found in data!")
        return False

    print("\n✅ PASSED: Data has 'kabupaten_kota' field")

    # Check if perangkat field exists (not zona)
    if "perangkat" not in first_entry:
        print("⚠️ WARNING: 'perangkat' field not found!")
        if "zona" in first_entry:
            print("Found 'zona' instead - migration from zona to perangkat needed!")
    else:
        print("✅ Data using 'perangkat' field (correct)")

    return True

def main():
    """Run all tests"""
    print("\n")
    print("🧪 TESTING KABUPATEN & AUTO-SELECT IMPLEMENTATION")
    print("=" * 60)

    tests = [
        test_kabupaten_kota,
        test_auto_select_setting,
        test_config_structure,
        test_zones,
        test_data_migration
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
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)

    passed = sum(results)
    total = len(results)

    print(f"Passed: {passed}/{total}")
    print(f"Failed: {total - passed}/{total}")

    if all(results):
        print("\n🎉 ALL TESTS PASSED! Implementation successful!")
        return 0
    else:
        print("\n⚠️ SOME TESTS FAILED! Please check the errors above.")
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
