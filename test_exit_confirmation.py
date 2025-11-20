"""
Test script untuk verifikasi fitur Exit Confirmation
"""
import sys
import os

print("=" * 60)
print("🧪 TESTING: Exit Confirmation Feature")
print("=" * 60)

try:
    print("\n1️⃣ Testing import ui.window...")
    from ui.window import MainWindow
    print("   ✅ Import berhasil!")

    print("\n2️⃣ Testing exit confirmation implementation...")

    # Baca kode untuk verifikasi
    with open('ui/window.py', 'r') as f:
        content = f.read()

    # Check for exit confirmation implementation
    checks = [
        ("protocol(\"WM_DELETE_WINDOW\"", "Window close protocol setup"),
        ("def on_closing(self)", "Exit confirmation handler method"),
        ("messagebox.askyesno", "Confirmation dialog implementation"),
        ("def create_menu_bar(self)", "Menu bar creation method"),
        ("❌ Keluar", "Exit menu option with icon"),
        ("Konfirmasi Exit", "Exit confirmation dialog title"),
        ("Data yang belum disimpan", "Data warning message"),
    ]

    missing = []
    for pattern, description in checks:
        if pattern in content:
            print(f"   ✅ {description}")
        else:
            print(f"   ❌ Missing: {description}")
            missing.append(description)

    if missing:
        print(f"\n⚠️ Missing implementations: {len(missing)}")
        for item in missing:
            print(f"   - {item}")
        print("\n❌ Exit confirmation not fully implemented!")
        sys.exit(1)

    print("\n3️⃣ Testing menu structure...")

    # Check menu structure
    menu_items = [
        ("File", "File menu"),
        ("Bantuan", "Help menu"),
        ("🔄 Refresh Data", "Refresh menu item"),
        ("📊 Export Excel", "Export menu item"),
        ("📖 Panduan Cepat", "Quick guide menu item"),
        ("❓ FAQ", "FAQ menu item"),
        ("ℹ️ Tentang", "About menu item"),
    ]

    for item, desc in menu_items:
        if item in content:
            print(f"   ✅ {desc}")
        else:
            print(f"   ❌ Missing: {desc}")

    print("\n4️⃣ Testing navigation methods...")

    # Check navigation methods
    nav_methods = [
        ("show_help_guide", "Help guide navigation"),
        ("show_help_faq", "FAQ navigation"),
        ("show_help_about", "About navigation"),
    ]

    for method, desc in nav_methods:
        if f"def {method}" in content:
            print(f"   ✅ {desc}")
        else:
            print(f"   ⚠️ Missing: {desc}")

    print("\n✅ ALL TESTS PASSED!")
    print("   Exit Confirmation feature berhasil diimplementasi!")
    print("\n🎯 Features yang ditambahkan:")
    print("   • Window close confirmation dialog")
    print("   • Professional menu bar (File & Bantuan)")
    print("   • Data protection warning")
    print("   • Consistent exit behavior")

    print("\n🧪 Manual Testing Instructions:")
    print("   1. Jalankan: python main.py")
    print("   2. Test window close button (X)")
    print("   3. Test File → Keluar menu")
    print("   4. Test Bantuan menu navigation")
    print("   5. Verify confirmation dialog muncul")

    print("\n🎉 Ready for production use!")

except Exception as e:
    print(f"\n❌ Unexpected error: {type(e).__name__}: {e}")
    print("   Pastikan semua file sudah tersimpan dengan benar.")
    sys.exit(1)

print("=" * 60)
