"""
Script untuk testing dan demo aplikasi Kalkulator Pelanggaran
"""
import os
import sys

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def check_dependencies():
    """Check if all required dependencies are installed"""
    required = {
        'ttkbootstrap': 'ttkbootstrap',
        'pandas': 'pandas',
        'openpyxl': 'openpyxl',
        'matplotlib': 'matplotlib'
    }

    missing = []
    for package, import_name in required.items():
        try:
            __import__(import_name)
            print(f"✅ {package} - OK")
        except ImportError:
            print(f"❌ {package} - MISSING")
            missing.append(package)

    if missing:
        print("\n⚠️ Beberapa dependencies belum terinstall!")
        print(f"Install dengan: pip install {' '.join(missing)}")
        return False

    print("\n✅ Semua dependencies terinstall!")
    return True

def check_files():
    """Check if all required files exist"""
    required_files = [
        'main.py',
        'config.json',
        'core/calculator.py',
        'core/data.py',
        'core/export.py',
        'ui/window.py'
    ]

    print("\n📁 Checking files...")
    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - MISSING")
            all_exist = False

    return all_exist

def create_sample_data():
    """Create sample data for testing"""
    import json
    from datetime import datetime, timedelta

    # Create data directory
    os.makedirs('data', exist_ok=True)

    # Sample data
    sample_data = []
    zones = ["Perangkat 1 (Repeater)", "Perangkat 2 (Base Station)", "Perangkat 3 (HT)"]
    indices = {
        "Perangkat 1 (Repeater)": [0.015, 0.022, 0.029],
        "Perangkat 2 (Base Station)": [0.010, 0.014, 0.019],
        "Perangkat 3 (HT)": [0.0009, 0.0012, 0.0015]
    }
    time_periods = ["0–12 bulan", "13–24 bulan", ">25 bulan"]
    percentages = [0.33, 0.67, 1.00]

    names = ["Ahmad Ridwan", "Budi Santoso", "Citra Dewi", "Doni Pratama", "Eka Putri"]
    locations = ["Site-JKT-001", "Site-BDG-002", "Site-SBY-003", "Site-MDN-004", "Site-MLG-005"]

    # Generate 10 sample entries
    for i in range(10):
        perangkat = zones[i % len(zones)]
        indeks = indices[perangkat][i % len(indices[perangkat])]
        time_idx = i % len(time_periods)
        time_period = time_periods[time_idx]
        percentage = percentages[time_idx]
        hasil = indeks * 7000 * percentage

        # Random date in last 30 days
        days_ago = 30 - (i * 3)
        timestamp = (datetime.now() - timedelta(days=days_ago)).strftime("%Y-%m-%d %H:%M:%S")

        entry = {
            "timestamp": timestamp,
            "nama_pelanggar": names[i % len(names)],
            "lokasi": locations[i % len(locations)],
            "perangkat": perangkat,
            "indeks": indeks,
            "masa_waktu": time_period,
            "persentase": percentage,
            "max_point": 7000,
            "hasil": round(hasil, 2),
            "keterangan": f"Sample data #{i+1}"
        }
        sample_data.append(entry)

    # Save to file
    with open('data/data.json', 'w') as f:
        json.dump(sample_data, f, indent=4)

    print(f"\n✅ Created {len(sample_data)} sample data entries in data/data.json")

def run_app():
    """Run the main application"""
    print("\n🚀 Starting Kalkulator Pelanggaran...")
    from ui.window import MainWindow

    app = MainWindow()
    app.mainloop()

def main():
    """Main test script"""
    print("=" * 60)
    print("🧮 KALKULATOR PELANGGARAN - TESTING SCRIPT")
    print("=" * 60)

    # Check dependencies
    print("\n📦 Checking dependencies...")
    if not check_dependencies():
        print("\n❌ Please install missing dependencies first!")
        return

    # Check files
    if not check_files():
        print("\n❌ Some files are missing!")
        return

    print("\n" + "=" * 60)

    # Ask user what to do
    print("\n📋 Menu:")
    print("1. Create sample data (10 entries)")
    print("2. Run application")
    print("3. Both (create sample + run)")
    print("4. Exit")

    choice = input("\nPilih opsi (1-4): ").strip()

    if choice == '1':
        create_sample_data()
    elif choice == '2':
        run_app()
    elif choice == '3':
        create_sample_data()
        run_app()
    elif choice == '4':
        print("\n👋 Goodbye!")
    else:
        print("\n❌ Invalid option!")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Application closed by user.")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
