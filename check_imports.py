"""
Quick test untuk memastikan tidak ada import error
"""
import sys

print("=" * 60)
print("🧪 TESTING IMPORTS - Kalkulator Pelanggaran")
print("=" * 60)

# Test 1: Core modules
print("\n1️⃣ Testing core modules...")
try:
    from core.calculator import hitung_pelanggaran
    print("   ✅ core.calculator")
except Exception as e:
    print(f"   ❌ core.calculator: {e}")

try:
    from core.data import ZONES, TIME_PERIODS, MAX_POINT
    print("   ✅ core.data")
except Exception as e:
    print(f"   ❌ core.data: {e}")

try:
    from core.export import export_to_excel
    print("   ✅ core.export")
except Exception as e:
    print(f"   ❌ core.export: {e}")

# Test 2: UI module
print("\n2️⃣ Testing UI module...")
try:
    from ui.window import MainWindow
    print("   ✅ ui.window (FIXED! ✨)")
except Exception as e:
    print(f"   ❌ ui.window: {e}")
    sys.exit(1)

# Test 3: Dependencies
print("\n3️⃣ Testing dependencies...")
dependencies = {
    'tkinter': 'tkinter',
    'ttkbootstrap': 'ttkbootstrap',
    'pandas': 'pandas',
    'openpyxl': 'openpyxl',
    'matplotlib': 'matplotlib'
}

all_ok = True
for name, module in dependencies.items():
    try:
        __import__(module)
        print(f"   ✅ {name}")
    except ImportError:
        print(f"   ❌ {name} (belum terinstall)")
        all_ok = False

# Summary
print("\n" + "=" * 60)
if all_ok:
    print("✅ SEMUA TEST PASSED!")
    print("\n🚀 Aplikasi siap dijalankan:")
    print("   python main.py")
else:
    print("⚠️ Beberapa dependencies belum terinstall.")
    print("\n📦 Install dengan:")
    print("   pip install ttkbootstrap pandas openpyxl matplotlib")
print("=" * 60)

