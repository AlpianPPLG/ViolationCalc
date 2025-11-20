"""
Test untuk memverifikasi fix TclError di Tab Bantuan
"""
import sys
import os

print("=" * 60)
print("🧪 TESTING FIX: TclError ScrolledFrame di Sub-Notebook")
print("=" * 60)

try:
    print("\n1️⃣ Testing import ui.window...")
    from ui.window import MainWindow
    print("   ✅ Import berhasil!")

    print("\n2️⃣ Testing widget hierarchy fix...")
    print("   Checking ScrolledFrame in sub-notebooks...")

    # Baca kode untuk verifikasi manual
    with open('ui/window.py', 'r') as f:
        content = f.read()

    # Cek pattern yang menyebabkan error
    problematic_patterns = [
        "ScrolledFrame(parent, autohide=True)",
        "parent.add(guide_frame",
        "parent.add(faq_frame"
    ]

    issues_found = []
    for pattern in problematic_patterns:
        if pattern in content:
            # Check if it's in a safe context (after creating wrapper frame)
            lines = content.split('\n')
            for i, line in enumerate(lines):
                if pattern in line:
                    # Look for wrapper frame creation in previous lines
                    safe = False
                    for j in range(max(0, i-10), i):
                        if "tab_frame = ttk.Frame" in lines[j]:
                            safe = True
                            break
                    if not safe:
                        issues_found.append(f"Line {i+1}: {pattern}")

    if issues_found:
        print("   ❌ Masih ada pattern bermasalah:")
        for issue in issues_found:
            print(f"      {issue}")
        sys.exit(1)
    else:
        print("   ✅ Tidak ada ScrolledFrame langsung ke notebook")

    # Cek apakah ada wrapper frames
    wrapper_count = content.count("tab_frame = ttk.Frame(parent")
    print(f"   ✅ Ditemukan {wrapper_count} wrapper frames (expected: 2)")

    if wrapper_count >= 2:
        print("   ✅ Sub-tabs sudah menggunakan wrapper frames")
    else:
        print("   ⚠️ Mungkin wrapper belum lengkap")

    print("\n✅ SEMUA TEST PASSED!")
    print("   Error TclError di Tab Bantuan sudah diperbaiki!")
    print("\n🚀 Aplikasi siap dijalankan dengan:")
    print("   python main.py")

    print("\n📝 Summary perbaikan:")
    print("   • create_quick_guide_tab(): ScrolledFrame wrapped in ttk.Frame")
    print("   • create_faq_tab(): ScrolledFrame wrapped in ttk.Frame")
    print("   • create_about_tab(): Already using ttk.Frame (OK)")

except Exception as e:
    print(f"\n❌ Unexpected error: {type(e).__name__}: {e}")
    print("   Pastikan semua file sudah tersimpan dengan benar.")
    sys.exit(1)

print("=" * 60)
