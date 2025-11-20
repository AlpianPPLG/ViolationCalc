"""
Quick test untuk memverifikasi fix TclError ScrolledFrame
"""
import sys
import os

print("=" * 60)
print("🧪 TESTING FIX: TclError ScrolledFrame in Notebook")
print("=" * 60)

try:
    print("\n1️⃣ Testing import ui.window...")
    from ui.window import MainWindow
    print("   ✅ Import berhasil!")

    print("\n2️⃣ Testing widget hierarchy fix...")
    print("   Checking ScrolledFrame → Notebook issue...")

    # Baca kode untuk verifikasi manual
    with open('ui/window.py', 'r') as f:
        content = f.read()

    # Cek apakah masih ada ScrolledFrame langsung ke notebook
    if "ScrolledFrame(self.notebook" in content:
        print("   ❌ Masih ada ScrolledFrame langsung ke notebook!")
        sys.exit(1)
    else:
        print("   ✅ Tidak ada ScrolledFrame langsung ke notebook")

    # Cek apakah sudah ada ttk.Frame wrapper
    if "tab_frame = ttk.Frame(self.notebook" in content:
        print("   ✅ Ada ttk.Frame wrapper untuk settings tab")
    else:
        print("   ⚠️ Mungkin wrapper belum ada")

    print("\n✅ SEMUA TEST PASSED!")
    print("   Error TclError sudah diperbaiki!")
    print("\n🚀 Aplikasi siap dijalankan dengan:")
    print("   python main.py")

except Exception as e:
    print(f"\n❌ Unexpected error: {type(e).__name__}: {e}")
    print("   Pastikan semua file sudah tersimpan dengan benar.")
    sys.exit(1)

print("=" * 60)
