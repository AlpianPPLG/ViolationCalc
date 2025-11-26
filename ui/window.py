import tkinter as tk
from tkinter import messagebox
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from ttkbootstrap.scrolled import ScrolledFrame
import os
from datetime import datetime
from core.data import ZONES, TIME_PERIODS, MAX_POINT, KABUPATEN_KOTA, AUTO_SELECT_ALL_INDICES, reload_config, load_config, save_config
from core.calculator import hitung_pelanggaran
from core.export import export_to_excel, load_history_data, save_history_data
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from collections import Counter

class MainWindow(ttk.Window):
    def __init__(self):
        super().__init__(themename="darkly")
        self.title("Kalkulator Pelanggaran - Sistem Manajemen Lengkap")
        self.geometry("1000x700")

        # Variables
        self.selected_kabupaten = tk.StringVar()
        self.selected_zone = tk.StringVar()
        self.selected_index = tk.DoubleVar()
        self.selected_time = tk.StringVar()
        self.result_var = tk.StringVar(value="Hasil: -")
        self.auto_select_enabled = tk.BooleanVar(value=AUTO_SELECT_ALL_INDICES)

        # Metadata variables
        self.nama_pelanggar = tk.StringVar()
        self.lokasi = tk.StringVar()
        self.keterangan = tk.StringVar()

        # Setup exit confirmation
        self.protocol("WM_DELETE_WINDOW", self.on_closing)

        self.setup_ui()
        self.load_dashboard_data()

    def on_closing(self):
        """Handle window close event with confirmation"""
        if messagebox.askyesno("Konfirmasi Exit",
                              "Apakah Anda yakin ingin keluar dari aplikasi?\n\n"
                              "Data yang belum disimpan akan hilang."):
            self.quit()
            self.destroy()

    def show_help_guide(self):
        """Navigate to Help tab and show Guide sub-tab"""
        self.notebook.select(4)  # Select Help tab (index 4, 0-based)
        # We'll set focus to guide sub-tab when the tab is created

    def show_help_faq(self):
        """Navigate to Help tab and show FAQ sub-tab"""
        self.notebook.select(4)  # Select Help tab (index 4, 0-based)

    def show_help_about(self):
        """Navigate to Help tab and show About sub-tab"""
        self.notebook.select(4)  # Select Help tab (index 4, 0-based)

    def setup_ui(self):
        # Create menu bar
        self.create_menu_bar()

        # Create Notebook for tabs
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill=BOTH, expand=YES, padx=10, pady=10)

        # Create tabs
        self.create_calculator_tab()
        self.create_history_tab()
        self.create_dashboard_tab()
        self.create_settings_tab()
        self.create_help_tab()  # New FAQ & Help tab

    def create_menu_bar(self):
        """Create menu bar with file and help menus"""
        menubar = tk.Menu(self)

        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="🔄 Refresh Data", command=self.refresh_history)
        file_menu.add_separator()
        file_menu.add_command(label="📊 Export Excel", command=self.export_history)
        file_menu.add_separator()
        file_menu.add_command(label="❌ Keluar", command=self.on_closing)
        menubar.add_cascade(label="File", menu=file_menu)

        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="📖 Panduan Cepat", command=self.show_help_guide)
        help_menu.add_command(label="❓ FAQ", command=self.show_help_faq)
        help_menu.add_command(label="ℹ️ Tentang", command=self.show_help_about)
        menubar.add_cascade(label="Bantuan", menu=help_menu)

        self.config(menu=menubar)

    def create_calculator_tab(self):
        """Tab 1: Kalkulator Pelanggaran"""
        calc_frame = ttk.Frame(self.notebook, padding=20)
        self.notebook.add(calc_frame, text="📊 Kalkulator")

        # Header
        header_label = ttk.Label(
            calc_frame,
            text="Kalkulator Poin Pelanggaran",
            font=("Helvetica", 18, "bold"),
            bootstyle="primary"
        )
        header_label.pack(pady=(0, 20))

        # Main content with scrollable frame
        content = ScrolledFrame(calc_frame, autohide=True)
        content.pack(fill=BOTH, expand=YES)

        # Metadata Group
        metadata_frame = ttk.Labelframe(content, text="📝 Data Pelanggar", padding=15)
        metadata_frame.pack(fill=X, pady=10)

        # Nama Pelanggar
        ttk.Label(metadata_frame, text="Nama Pelanggar").pack(anchor=W, pady=(0, 5))
        nama_entry = ttk.Entry(metadata_frame, textvariable=self.nama_pelanggar)
        nama_entry.pack(fill=X, pady=(0, 15))

        # Lokasi/Site ID
        ttk.Label(metadata_frame, text="Lokasi/Site ID").pack(anchor=W, pady=(0, 5))
        lokasi_entry = ttk.Entry(metadata_frame, textvariable=self.lokasi)
        lokasi_entry.pack(fill=X, pady=(0, 15))

        # Keterangan
        ttk.Label(metadata_frame, text="Keterangan Tambahan").pack(anchor=W, pady=(0, 5))
        keterangan_entry = ttk.Entry(metadata_frame, textvariable=self.keterangan)
        keterangan_entry.pack(fill=X, pady=(0, 5))

        # Input Group
        input_frame = ttk.Labelframe(content, text="🔢 Data Perhitungan", padding=15)
        input_frame.pack(fill=X, pady=10)

        # Kabupaten/Kota Selection
        ttk.Label(input_frame, text="Pilih Kabupaten/Kota").pack(anchor=W, pady=(0, 5))
        self.kabupaten_combo = ttk.Combobox(
            input_frame,
            textvariable=self.selected_kabupaten,
            values=KABUPATEN_KOTA,
            state="readonly"
        )
        self.kabupaten_combo.pack(fill=X, pady=(0, 15))

        # Zone Selection
        ttk.Label(input_frame, text="Pilih Perangkat").pack(anchor=W, pady=(0, 5))
        self.zone_combo = ttk.Combobox(
            input_frame,
            textvariable=self.selected_zone,
            values=list(ZONES.keys()),
            state="readonly"
        )
        self.zone_combo.pack(fill=X, pady=(0, 15))
        self.zone_combo.bind("<<ComboboxSelected>>", self.on_zone_change)

        # Index Selection
        ttk.Label(input_frame, text="Pilih Indeks").pack(anchor=W, pady=(0, 5))
        self.index_combo = ttk.Combobox(
            input_frame,
            state="disabled"
        )
        self.index_combo.pack(fill=X, pady=(0, 15))

        # Time Selection
        ttk.Label(input_frame, text="Masa Waktu").pack(anchor=W, pady=(0, 5))
        self.time_combo = ttk.Combobox(
            input_frame,
            textvariable=self.selected_time,
            values=list(TIME_PERIODS.keys()),
            state="readonly"
        )
        self.time_combo.pack(fill=X, pady=(0, 5))

        # Action Buttons
        btn_frame = ttk.Frame(content)
        btn_frame.pack(fill=X, pady=20)

        calc_btn = ttk.Button(
            btn_frame,
            text="🧮 Hitung",
            command=self.calculate,
            bootstyle="success",
            width=15
        )
        calc_btn.pack(side=LEFT, padx=5, expand=YES, fill=X)

        reset_btn = ttk.Button(
            btn_frame,
            text="🔄 Reset",
            command=self.reset_form,
            bootstyle="danger-outline",
            width=15
        )
        reset_btn.pack(side=RIGHT, padx=5, expand=YES, fill=X)

        # Result Display
        result_frame = ttk.Labelframe(content, text="✅ Hasil Perhitungan", padding=20, bootstyle="info")
        result_frame.pack(fill=X, pady=10)

        self.result_label = ttk.Label(
            result_frame,
            textvariable=self.result_var,
            font=("Helvetica", 20, "bold"),
            anchor=CENTER
        )
        self.result_label.pack(fill=X)

    def create_history_tab(self):
        """Tab 2: Riwayat & Manajemen Data"""
        history_frame = ttk.Frame(self.notebook, padding=20)
        self.notebook.add(history_frame, text="📋 Riwayat")

        # Header
        header_label = ttk.Label(
            history_frame,
            text="Riwayat Perhitungan",
            font=("Helvetica", 18, "bold"),
            bootstyle="primary"
        )
        header_label.pack(pady=(0, 10))

        # Search and filter frame
        search_frame = ttk.Frame(history_frame)
        search_frame.pack(fill=X, pady=10)

        ttk.Label(search_frame, text="🔍 Cari:").pack(side=LEFT, padx=(0, 5))
        self.search_var = tk.StringVar()
        self.search_var.trace('w', self.filter_history)
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=30)
        search_entry.pack(side=LEFT, padx=5)

        ttk.Button(
            search_frame,
            text="🔄 Refresh",
            command=self.refresh_history,
            bootstyle="info-outline"
        ).pack(side=LEFT, padx=5)

        ttk.Button(
            search_frame,
            text="📊 Export Excel",
            command=self.export_history,
            bootstyle="success"
        ).pack(side=RIGHT, padx=5)

        ttk.Button(
            search_frame,
            text="🗑️ Hapus Terpilih",
            command=self.delete_selected,
            bootstyle="danger-outline"
        ).pack(side=RIGHT, padx=5)

        # Treeview for history
        tree_frame = ttk.Frame(history_frame)
        tree_frame.pack(fill=BOTH, expand=YES, pady=10)

        # Scrollbars
        vsb = ttk.Scrollbar(tree_frame, orient="vertical")
        hsb = ttk.Scrollbar(tree_frame, orient="horizontal")

        # Create Treeview
        columns = ("timestamp", "nama", "lokasi", "kabupaten", "perangkat", "indeks", "waktu", "hasil", "keterangan")
        self.history_tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            show="tree headings",
            yscrollcommand=vsb.set,
            xscrollcommand=hsb.set,
            selectmode="extended"
        )

        vsb.config(command=self.history_tree.yview)
        hsb.config(command=self.history_tree.xview)

        # Define columns
        self.history_tree.column("#0", width=50, minwidth=50)
        self.history_tree.column("timestamp", width=150, minwidth=100)
        self.history_tree.column("nama", width=150, minwidth=100)
        self.history_tree.column("lokasi", width=120, minwidth=100)
        self.history_tree.column("kabupaten", width=180, minwidth=150)
        self.history_tree.column("perangkat", width=150, minwidth=100)
        self.history_tree.column("indeks", width=80, minwidth=60)
        self.history_tree.column("waktu", width=120, minwidth=80)
        self.history_tree.column("hasil", width=100, minwidth=80)
        self.history_tree.column("keterangan", width=200, minwidth=100)

        # Define headings
        self.history_tree.heading("#0", text="No")
        self.history_tree.heading("timestamp", text="Tanggal & Waktu", command=lambda: self.sort_column("timestamp", False))
        self.history_tree.heading("nama", text="Nama Pelanggar")
        self.history_tree.heading("lokasi", text="Lokasi/Site ID")
        self.history_tree.heading("kabupaten", text="Kabupaten/Kota")
        self.history_tree.heading("perangkat", text="Perangkat")
        self.history_tree.heading("indeks", text="Indeks")
        self.history_tree.heading("waktu", text="Masa Waktu")
        self.history_tree.heading("hasil", text="Poin", command=lambda: self.sort_column("hasil", False))
        self.history_tree.heading("keterangan", text="Keterangan")

        # Grid layout
        self.history_tree.grid(row=0, column=0, sticky='nsew')
        vsb.grid(row=0, column=1, sticky='ns')
        hsb.grid(row=1, column=0, sticky='ew')

        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)

        # Info label (MUST be created BEFORE refresh_history)
        self.history_info = ttk.Label(
            history_frame,
            text="Total: 0 data",
            font=("Helvetica", 9),
            bootstyle="secondary"
        )
        self.history_info.pack(pady=5)

        # Load history data (called AFTER history_info is created)
        self.refresh_history()

    def create_dashboard_tab(self):
        """Tab 3: Dashboard Visualisasi"""
        dashboard_frame = ttk.Frame(self.notebook, padding=20)
        self.notebook.add(dashboard_frame, text="📈 Dashboard")

        # Header
        header_label = ttk.Label(
            dashboard_frame,
            text="Dashboard Statistik Pelanggaran",
            font=("Helvetica", 18, "bold"),
            bootstyle="primary"
        )
        header_label.pack(pady=(0, 10))

        # Stats cards
        stats_frame = ttk.Frame(dashboard_frame)
        stats_frame.pack(fill=X, pady=10)

        self.total_card = self.create_stat_card(stats_frame, "Total Pelanggaran", "0", "info")
        self.total_card.pack(side=LEFT, padx=5, expand=YES, fill=X)

        self.avg_card = self.create_stat_card(stats_frame, "Rata-rata Poin", "0", "warning")
        self.avg_card.pack(side=LEFT, padx=5, expand=YES, fill=X)

        self.max_card = self.create_stat_card(stats_frame, "Poin Tertinggi", "0", "danger")
        self.max_card.pack(side=LEFT, padx=5, expand=YES, fill=X)

        # Charts container
        charts_frame = ttk.Frame(dashboard_frame)
        charts_frame.pack(fill=BOTH, expand=YES, pady=10)

        # Left chart - Perangkat distribution
        left_frame = ttk.Labelframe(charts_frame, text="📊 Distribusi per Perangkat", padding=10)
        left_frame.pack(side=LEFT, fill=BOTH, expand=YES, padx=(0, 5))

        self.perangkat_chart_frame = ttk.Frame(left_frame)
        self.perangkat_chart_frame.pack(fill=BOTH, expand=YES)

        # Right chart - Time period distribution
        right_frame = ttk.Labelframe(charts_frame, text="⏱️ Distribusi Masa Waktu", padding=10)
        right_frame.pack(side=RIGHT, fill=BOTH, expand=YES, padx=(5, 0))

        self.time_chart_frame = ttk.Frame(right_frame)
        self.time_chart_frame.pack(fill=BOTH, expand=YES)

        # Refresh button
        ttk.Button(
            dashboard_frame,
            text="🔄 Refresh Dashboard",
            command=self.load_dashboard_data,
            bootstyle="info"
        ).pack(pady=10)

    def create_settings_tab(self):
        """Tab 4: Pengaturan"""
        # Create regular frame for notebook (ScrolledFrame can't be added directly to Notebook)
        tab_frame = ttk.Frame(self.notebook, padding=5)
        self.notebook.add(tab_frame, text="⚙️ Pengaturan")

        # Create ScrolledFrame inside the tab frame
        settings_frame = ScrolledFrame(tab_frame, autohide=True)
        settings_frame.pack(fill=BOTH, expand=YES, padx=15, pady=15)

        # Header
        header_label = ttk.Label(
            settings_frame,
            text="Pengaturan Sistem",
            font=("Helvetica", 18, "bold"),
            bootstyle="primary"
        )
        header_label.pack(pady=(0, 20))

        # Max Point Setting
        maxpoint_frame = ttk.Labelframe(settings_frame, text="🎯 Nilai Max Point", padding=15)
        maxpoint_frame.pack(fill=X, pady=10)

        ttk.Label(maxpoint_frame, text="Max Point saat ini:").pack(anchor=W)
        self.max_point_var = tk.IntVar(value=MAX_POINT)
        max_point_spinbox = ttk.Spinbox(
            maxpoint_frame,
            from_=1000,
            to=50000,
            increment=100,
            textvariable=self.max_point_var,
            width=20
        )
        max_point_spinbox.pack(anchor=W, pady=5)

        # Zones Management
        zones_frame = ttk.Labelframe(settings_frame, text="🗺️ Manajemen Perangkat", padding=15)
        zones_frame.pack(fill=X, pady=10)

        # Zone list
        self.zones_text = tk.Text(zones_frame, height=10, width=50)
        self.zones_text.pack(fill=BOTH, expand=YES, pady=5)
        self.load_zones_to_text()

        zones_info = ttk.Label(
            zones_frame,
            text="Format: Nama Perangkat: [indeks1, indeks2, indeks3]",
            font=("Helvetica", 8),
            bootstyle="secondary"
        )
        zones_info.pack(anchor=W, pady=(5, 0))

        # Time Periods Management
        time_frame = ttk.Labelframe(settings_frame, text="⏰ Pengaturan Masa Waktu", padding=15)
        time_frame.pack(fill=X, pady=10)

        self.time_text = tk.Text(time_frame, height=6, width=50)
        self.time_text.pack(fill=BOTH, expand=YES, pady=5)
        self.load_time_periods_to_text()

        time_info = ttk.Label(
            time_frame,
            text="Format: Nama Periode: Persentase (contoh: 0-12 bulan: 0.33)",
            font=("Helvetica", 8),
            bootstyle="secondary"
        )
        time_info.pack(anchor=W, pady=(5, 0))

        # Auto-Select All Indices Setting
        autoselect_frame = ttk.Labelframe(settings_frame, text="🎛️ Pengaturan Auto-Select Semua Indeks", padding=15)
        autoselect_frame.pack(fill=X, pady=10)

        self.auto_select_checkbox = ttk.Checkbutton(
            autoselect_frame,
            text="Aktifkan auto-select SEMUA indeks (menghitung semua sekaligus)",
            variable=self.auto_select_enabled,
            bootstyle="success-round-toggle"
        )
        self.auto_select_checkbox.pack(anchor=W, pady=5)

        autoselect_info = ttk.Label(
            autoselect_frame,
            text="Jika diaktifkan, opsi 'Semua Indeks' akan otomatis terpilih dan menghitung SEMUA indeks sekaligus.\nContoh: Perangkat 1 akan menghitung 0.015 + 0.022 + 0.029 = Total Poin",
            font=("Helvetica", 8),
            bootstyle="secondary",
            justify=LEFT
        )
        autoselect_info.pack(anchor=W, pady=(5, 0))

        # Action buttons
        btn_frame = ttk.Frame(settings_frame)
        btn_frame.pack(fill=X, pady=20)

        ttk.Button(
            btn_frame,
            text="💾 Simpan Pengaturan",
            command=self.save_settings,
            bootstyle="success",
            width=20
        ).pack(side=LEFT, padx=5, expand=YES, fill=X)

        ttk.Button(
            btn_frame,
            text="↺ Reset ke Default",
            command=self.reset_settings,
            bootstyle="warning-outline",
            width=20
        ).pack(side=RIGHT, padx=5, expand=YES, fill=X)

        # Footer info
        footer = ttk.Label(
            settings_frame,
            text="⚠️ Perubahan pengaturan akan diterapkan setelah restart aplikasi",
            font=("Helvetica", 9),
            bootstyle="warning"
        )
        footer.pack(pady=10)

    def create_help_tab(self):
        """Tab 5: FAQ & Panduan Penggunaan"""
        # Create wrapper frame
        tab_frame = ttk.Frame(self.notebook, padding=5)
        self.notebook.add(tab_frame, text="❓ Bantuan")

        # Create ScrolledFrame for content
        help_frame = ScrolledFrame(tab_frame, autohide=True)
        help_frame.pack(fill=BOTH, expand=YES, padx=15, pady=15)

        # Header
        header_label = ttk.Label(
            help_frame,
            text="❓ FAQ & Panduan Penggunaan",
            font=("Helvetica", 20, "bold"),
            bootstyle="info"
        )
        header_label.pack(pady=(0, 10))

        # Subtitle
        subtitle = ttk.Label(
            help_frame,
            text="Frequently Asked Questions & User Guide",
            font=("Helvetica", 10),
            bootstyle="secondary"
        )
        subtitle.pack(pady=(0, 20))

        # Create notebook for sub-tabs
        sub_notebook = ttk.Notebook(help_frame)
        sub_notebook.pack(fill=BOTH, expand=YES, pady=10)

        # Tab 1: Panduan Cepat
        self.create_quick_guide_tab(sub_notebook)

        # Tab 2: FAQ
        self.create_faq_tab(sub_notebook)

        # Tab 3: Tentang
        self.create_about_tab(sub_notebook)

        # Copyright Footer
        copyright_frame = ttk.Frame(help_frame, bootstyle="dark")
        copyright_frame.pack(fill=X, pady=20)

        copyright_label = ttk.Label(
            copyright_frame,
            text="© 2025 @Alpian - All Rights Reserved",
            font=("Helvetica", 10, "bold"),
            bootstyle="inverse-info",
            anchor=CENTER
        )
        copyright_label.pack(pady=10)

    def create_quick_guide_tab(self, parent):
        """Sub-tab: Panduan Cepat"""
        # Create wrapper frame for notebook
        tab_frame = ttk.Frame(parent, padding=5)
        parent.add(tab_frame, text="📖 Panduan Cepat")

        # Create ScrolledFrame inside wrapper
        guide_frame = ScrolledFrame(tab_frame, autohide=True)
        guide_frame.pack(fill=BOTH, expand=YES, padx=10, pady=10)

        content = ttk.Frame(guide_frame, padding=20)
        content.pack(fill=BOTH, expand=YES)

        # Section 1: Menghitung Pelanggaran
        section1 = ttk.Labelframe(content, text="🧮 Cara Menghitung Poin Pelanggaran", padding=15)
        section1.pack(fill=X, pady=10)

        guide1 = """
1. Buka tab "📊 Kalkulator"
2. Isi data pelanggar (opsional):
   • Nama Pelanggar
   • Lokasi/Site ID
   • Keterangan Tambahan
3. Pilih Perangkat dari dropdown
4. Pilih Indeks (muncul otomatis)
5. Pilih Masa Waktu
6. Klik tombol "🧮 Hitung"
7. Hasil akan muncul dan tersimpan otomatis
        """
        ttk.Label(section1, text=guide1, font=("Consolas", 9), justify=LEFT).pack(anchor=W)

        # Section 2: Melihat Riwayat
        section2 = ttk.Labelframe(content, text="📋 Cara Melihat & Mengelola Riwayat", padding=15)
        section2.pack(fill=X, pady=10)

        guide2 = """
1. Buka tab "📋 Riwayat"
2. Gunakan kotak pencarian untuk filter data
3. Klik header kolom untuk mengurutkan
4. Untuk menghapus:
   • Pilih data (Ctrl+Click untuk multiple)
   • Klik "🗑️ Hapus Terpilih"
   • Konfirmasi penghapusan
5. Untuk export Excel:
   • Klik "📊 Export Excel"
   • File tersimpan di folder exports/
        """
        ttk.Label(section2, text=guide2, font=("Consolas", 9), justify=LEFT).pack(anchor=W)

        # Section 3: Dashboard
        section3 = ttk.Labelframe(content, text="📈 Cara Menggunakan Dashboard", padding=15)
        section3.pack(fill=X, pady=10)

        guide3 = """
1. Buka tab "📈 Dashboard"
2. Lihat statistik di bagian atas:
   • Total Pelanggaran
   • Rata-rata Poin
   • Poin Tertinggi
3. Analisa grafik:
   • Pie Chart: Distribusi per perangkat
   • Bar Chart: Distribusi per masa waktu
4. Klik "🔄 Refresh Dashboard" untuk update data
        """
        ttk.Label(section3, text=guide3, font=("Consolas", 9), justify=LEFT).pack(anchor=W)

        # Section 4: Pengaturan
        section4 = ttk.Labelframe(content, text="⚙️ Cara Mengubah Pengaturan", padding=15)
        section4.pack(fill=X, pady=10)

        guide4 = """
1. Buka tab "⚙️ Pengaturan"
2. Ubah Max Point dengan spinbox
3. Edit Perangkat & Indeks di text area:
   Format: Nama Perangkat: [indeks1, indeks2, indeks3]
4. Edit Masa Waktu & Persentase:
   Format: Nama Periode: persentase
5. Klik "💾 Simpan Pengaturan"
6. Restart aplikasi untuk menerapkan perubahan
        """
        ttk.Label(section4, text=guide4, font=("Consolas", 9), justify=LEFT).pack(anchor=W)

    def create_faq_tab(self, parent):
        """Sub-tab: FAQ"""
        # Create wrapper frame for notebook
        tab_frame = ttk.Frame(parent, padding=5)
        parent.add(tab_frame, text="❓ FAQ")

        # Create ScrolledFrame inside wrapper
        faq_frame = ScrolledFrame(tab_frame, autohide=True)
        faq_frame.pack(fill=BOTH, expand=YES, padx=10, pady=10)

        content = ttk.Frame(faq_frame, padding=20)
        content.pack(fill=BOTH, expand=YES)

        # FAQ Items
        faqs = [
            ("Bagaimana rumus perhitungan poin?",
             "Poin = Indeks × Max Point × Persentase Waktu\nContoh: 0.015 × 7000 × 0.33 = 34.65 poin"),

            ("Data disimpan di mana?",
             "Data tersimpan di file data/data.json\nKonfigurasi di config.json\nBackup rutin disarankan!"),

            ("Bagaimana cara backup data?",
             "1. Copy folder data/ dan file config.json\n2. Atau gunakan Export Excel secara rutin\n3. Simpan di lokasi aman (cloud/external drive)"),

            ("Aplikasi lambat atau hang?",
             "1. Restart aplikasi\n2. Hapus folder __pycache__\n3. Export dan archive data lama\n4. Optimal untuk < 5000 entries"),

            ("Export Excel gagal?",
             "Reinstall dependencies:\npip install --force-reinstall pandas openpyxl"),

            ("Pengaturan tidak tersimpan?",
             "1. Cek format input (lihat hint)\n2. Pastikan config.json tidak read-only\n3. Tutup aplikasi dengan benar\n4. Jalankan sebagai Administrator"),

            ("Grafik tidak muncul?",
             "1. Pastikan ada data (minimal 1 entry)\n2. Klik Refresh Dashboard\n3. Reinstall matplotlib jika perlu:\n   pip install --force-reinstall matplotlib"),

            ("Bisa multi-user?",
             "Saat ini single-user. Untuk multi-user,\nperlu setup file sharing atau database terpusat\n(roadmap versi 3.0)"),
        ]

        for i, (question, answer) in enumerate(faqs, 1):
            # Question
            q_frame = ttk.Frame(content, bootstyle="info")
            q_frame.pack(fill=X, pady=5)

            q_label = ttk.Label(
                q_frame,
                text=f"Q{i}: {question}",
                font=("Helvetica", 10, "bold"),
                bootstyle="info",
                wraplength=700
            )
            q_label.pack(anchor=W, padx=10, pady=5)

            # Answer
            a_frame = ttk.Frame(content)
            a_frame.pack(fill=X, pady=(0, 15), padx=20)

            a_label = ttk.Label(
                a_frame,
                text=f"A: {answer}",
                font=("Consolas", 9),
                justify=LEFT,
                wraplength=680
            )
            a_label.pack(anchor=W)

    def create_about_tab(self, parent):
        """Sub-tab: Tentang Aplikasi"""
        about_frame = ttk.Frame(parent, padding=20)
        parent.add(about_frame, text="ℹ️ Tentang")

        # Logo/Icon placeholder
        icon_label = ttk.Label(
            about_frame,
            text="🧮",
            font=("Helvetica", 48)
        )
        icon_label.pack(pady=20)

        # App Name
        name_label = ttk.Label(
            about_frame,
            text="Kalkulator Pelanggaran",
            font=("Helvetica", 24, "bold"),
            bootstyle="primary"
        )
        name_label.pack(pady=5)

        # Version
        version_label = ttk.Label(
            about_frame,
            text="Version 2.0",
            font=("Helvetica", 12),
            bootstyle="secondary"
        )
        version_label.pack(pady=5)

        # Description
        desc_frame = ttk.Labelframe(about_frame, text="Deskripsi", padding=20)
        desc_frame.pack(fill=X, pady=20)

        description = """
Aplikasi desktop untuk menghitung dan mengelola poin pelanggaran
dengan fitur manajemen data lengkap, visualisasi dashboard, dan
ekspor laporan ke Excel.

Fitur Utama:
• Kalkulator Poin Otomatis
• Manajemen Riwayat dengan Pencarian
• Dashboard Visualisasi (Charts & Statistik)
• Export ke Excel dengan Format Rapi
• Pengaturan Fleksibel (Perangkat, Indeks, Max Point)
• Dark Theme Modern UI
        """
        ttk.Label(desc_frame, text=description, font=("Helvetica", 10), justify=LEFT).pack()

        # Tech Stack
        tech_frame = ttk.Labelframe(about_frame, text="Teknologi", padding=20)
        tech_frame.pack(fill=X, pady=10)

        tech_text = """
• Python 3.11+
• Tkinter & ttkbootstrap (Modern GUI)
• Pandas & Openpyxl (Excel Export)
• Matplotlib (Data Visualization)
• JSON (Data Storage)
        """
        ttk.Label(tech_frame, text=tech_text, font=("Consolas", 9), justify=LEFT).pack()

        # Developer Info
        dev_frame = ttk.Labelframe(about_frame, text="Developer", padding=20, bootstyle="info")
        dev_frame.pack(fill=X, pady=10)

        dev_text = """
Dikembangkan oleh: @Alpian
Tanggal Rilis: November 2025
Status: Production Ready ✅
        """
        ttk.Label(dev_frame, text=dev_text, font=("Helvetica", 10), justify=CENTER).pack()

        # Copyright
        copyright_frame = ttk.Frame(about_frame, bootstyle="dark")
        copyright_frame.pack(fill=X, pady=20)

        copyright_text = """
© 2025 @Alpian - All Rights Reserved

Aplikasi ini dilindungi hak cipta.
Penggunaan untuk keperluan komersial memerlukan izin tertulis.
        """
        ttk.Label(
            copyright_frame,
            text=copyright_text,
            font=("Helvetica", 9, "bold"),
            bootstyle="inverse-dark",
            justify=CENTER
        ).pack(pady=15)

        # Contact/Support
        support_frame = ttk.Labelframe(about_frame, text="Support & Dokumentasi", padding=15)
        support_frame.pack(fill=X, pady=10)

        support_text = """
📚 Dokumentasi Lengkap:
   • README.md - Dokumentasi teknis
   • PANDUAN.md - User guide lengkap
   • FAQ.md - Pertanyaan umum
   • ERROR_LOG.md - Troubleshooting

🧪 Test Scripts:
   • test_app.py - Test dengan sample data
   • check_imports.py - Verifikasi dependencies
        """
        ttk.Label(support_frame, text=support_text, font=("Consolas", 9), justify=LEFT).pack()

    def create_stat_card(self, parent, title, value, style):
        """Helper to create statistic card"""
        card = ttk.Frame(parent, bootstyle=style)

        ttk.Label(
            card,
            text=title,
            font=("Helvetica", 10),
            bootstyle=f"{style}"
        ).pack(pady=(10, 5))

        value_label = ttk.Label(
            card,
            text=value,
            font=("Helvetica", 24, "bold"),
            bootstyle=f"{style}"
        )
        value_label.pack(pady=(0, 10))

        # Store reference for updating
        card.value_label = value_label
        return card

    def on_zone_change(self, event):
        zone = self.selected_zone.get()
        if zone in ZONES:
            indices = ZONES[zone]

            # Add "Semua Indeks" option if auto-select enabled
            if self.auto_select_enabled.get():
                # Create display values with "Semua Indeks" option
                display_values = ["Semua Indeks"] + indices
                self.index_combo['values'] = display_values
                self.index_combo['state'] = 'readonly'
                # Auto-select "Semua Indeks"
                self.index_combo.set("Semua Indeks")
            else:
                self.index_combo['values'] = indices
                self.index_combo['state'] = 'readonly'
                self.index_combo.set('')

    def calculate(self):
        # Validation
        if not self.selected_zone.get():
            messagebox.showwarning("Peringatan", "Silakan pilih Perangkat terlebih dahulu!")
            return

        if not self.index_combo.get():
            messagebox.showwarning("Peringatan", "Silakan pilih Indeks!")
            return

        if not self.selected_time.get():
            messagebox.showwarning("Peringatan", "Silakan pilih Masa Waktu!")
            return

        try:
            # Get values
            selected_index = self.index_combo.get()
            waktu_str = self.selected_time.get()
            persentase = TIME_PERIODS[waktu_str]
            zone = self.selected_zone.get()

            # Check if "Semua Indeks" is selected
            if selected_index == "Semua Indeks":
                # Calculate for all indices
                indices = ZONES[zone]
                total_hasil = 0
                hasil_detail = []

                for idx in indices:
                    hasil_per_indeks = hitung_pelanggaran(idx, persentase, MAX_POINT)
                    total_hasil += hasil_per_indeks
                    hasil_detail.append(f"  • Indeks {idx}: {hasil_per_indeks:,.2f} poin")

                # Update UI with total
                self.result_var.set(f"{total_hasil:,.2f} Poin (Total)")

                # Save Data with all indices
                indeks_str = ", ".join([str(i) for i in indices])
                self.save_data(indeks_str, waktu_str, persentase, total_hasil)

                # Show success message with details
                detail_text = "\n".join(hasil_detail)
                messagebox.showinfo("Sukses",
                    f"Perhitungan berhasil untuk SEMUA indeks!\n\n{detail_text}\n\n"
                    f"TOTAL POIN: {total_hasil:,.2f}")
            else:
                # Single index calculation (original behavior)
                indeks = float(selected_index)

                # Calculate
                hasil = hitung_pelanggaran(indeks, persentase, MAX_POINT)

                # Update UI
                self.result_var.set(f"{hasil:,.2f} Poin")

                # Save Data
                self.save_data(indeks, waktu_str, persentase, hasil)

                # Show success message
                messagebox.showinfo("Sukses", f"Perhitungan berhasil!\nPoin Pelanggaran: {hasil:,.2f}")

        except ValueError as e:
            messagebox.showerror("Error", f"Terjadi kesalahan dalam konversi data: {str(e)}")

    def save_data(self, indeks, waktu, persentase, hasil):
        data_entry = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "nama_pelanggar": self.nama_pelanggar.get() or "-",
            "lokasi": self.lokasi.get() or "-",
            "kabupaten_kota": self.selected_kabupaten.get() or "-",
            "perangkat": self.selected_zone.get(),
            "indeks": indeks,
            "masa_waktu": waktu,
            "persentase": persentase,
            "max_point": MAX_POINT,
            "hasil": round(hasil, 2),
            "keterangan": self.keterangan.get() or "-"
        }

        existing_data = load_history_data()
        existing_data.append(data_entry)
        save_history_data(existing_data)

    def reset_form(self):
        self.selected_kabupaten.set("")
        self.selected_zone.set("")
        self.index_combo.set("")
        self.index_combo['state'] = 'disabled'
        self.selected_time.set("")
        self.nama_pelanggar.set("")
        self.lokasi.set("")
        self.keterangan.set("")
        self.result_var.set("Hasil: -")

    def refresh_history(self):
        """Refresh history treeview"""
        # Clear existing items
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)

        # Load data
        data = load_history_data()

        # Insert data
        for idx, entry in enumerate(data, 1):
            self.history_tree.insert(
                "",
                "end",
                text=str(idx),
                values=(
                    entry.get("timestamp", "-"),
                    entry.get("nama_pelanggar", "-"),
                    entry.get("lokasi", "-"),
                    entry.get("kabupaten_kota", "-"),
                    entry.get("perangkat", "-"),
                    entry.get("indeks", "-"),
                    entry.get("masa_waktu", "-"),
                    f"{entry.get('hasil', 0):,.2f}",
                    entry.get("keterangan", "-")
                )
            )

        # Update info
        self.history_info.config(text=f"Total: {len(data)} data")

    def filter_history(self, *args):
        """Filter history based on search query"""
        query = self.search_var.get().lower()

        # Clear existing items
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)

        # Load data
        data = load_history_data()

        # Filter and insert data
        count = 0
        for idx, entry in enumerate(data, 1):
            # Check if query matches any field
            if query in str(entry.get("timestamp", "")).lower() or \
               query in str(entry.get("nama_pelanggar", "")).lower() or \
               query in str(entry.get("lokasi", "")).lower() or \
               query in str(entry.get("kabupaten_kota", "")).lower() or \
               query in str(entry.get("perangkat", "")).lower() or \
               query in str(entry.get("keterangan", "")).lower():

                self.history_tree.insert(
                    "",
                    "end",
                    text=str(idx),
                    values=(
                        entry.get("timestamp", "-"),
                        entry.get("nama_pelanggar", "-"),
                        entry.get("lokasi", "-"),
                        entry.get("kabupaten_kota", "-"),
                        entry.get("perangkat", "-"),
                        entry.get("indeks", "-"),
                        entry.get("masa_waktu", "-"),
                        f"{entry.get('hasil', 0):,.2f}",
                        entry.get("keterangan", "-")
                    )
                )
                count += 1

        # Update info
        self.history_info.config(text=f"Menampilkan: {count} dari {len(data)} data")

    def sort_column(self, col, reverse):
        """Sort treeview column"""
        data = load_history_data()

        # Sort data
        if col == "hasil":
            data.sort(key=lambda x: x.get("hasil", 0), reverse=reverse)
        elif col == "timestamp":
            data.sort(key=lambda x: x.get("timestamp", ""), reverse=reverse)

        # Refresh display
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)

        for idx, entry in enumerate(data, 1):
            self.history_tree.insert(
                "",
                "end",
                text=str(idx),
                values=(
                    entry.get("timestamp", "-"),
                    entry.get("nama_pelanggar", "-"),
                    entry.get("lokasi", "-"),
                    entry.get("kabupaten_kota", "-"),
                    entry.get("perangkat", "-"),
                    entry.get("indeks", "-"),
                    entry.get("masa_waktu", "-"),
                    f"{entry.get('hasil', 0):,.2f}",
                    entry.get("keterangan", "-")
                )
            )

        # Update heading for next sort
        self.history_tree.heading(col, command=lambda: self.sort_column(col, not reverse))

    def delete_selected(self):
        """Delete selected items from history"""
        selected = self.history_tree.selection()

        if not selected:
            messagebox.showwarning("Peringatan", "Pilih data yang ingin dihapus!")
            return

        # Confirm deletion
        if not messagebox.askyesno("Konfirmasi", f"Hapus {len(selected)} data terpilih?"):
            return

        # Get indices to delete (in reverse order to avoid index shifting)
        indices = []
        for item in selected:
            item_text = self.history_tree.item(item, "text")
            indices.append(int(item_text) - 1)

        indices.sort(reverse=True)

        # Delete from data
        data = load_history_data()
        for idx in indices:
            if 0 <= idx < len(data):
                data.pop(idx)

        save_history_data(data)

        # Refresh display
        self.refresh_history()
        messagebox.showinfo("Sukses", "Data berhasil dihapus!")

    def export_history(self):
        """Export history to Excel"""
        data = load_history_data()

        if not data:
            messagebox.showwarning("Peringatan", "Tidak ada data untuk diekspor!")
            return

        try:
            filepath = export_to_excel(data)
            messagebox.showinfo("Sukses", f"Data berhasil diekspor ke:\n{filepath}")

            # Ask to open file location
            if messagebox.askyesno("Buka Folder?", "Buka lokasi file yang diekspor?"):
                os.startfile(os.path.dirname(filepath))

        except Exception as e:
            messagebox.showerror("Error", f"Gagal mengekspor data:\n{str(e)}")

    def load_dashboard_data(self):
        """Load and display dashboard statistics and charts"""
        data = load_history_data()

        if not data:
            # Show empty state
            self.total_card.value_label.config(text="0")
            self.avg_card.value_label.config(text="0")
            self.max_card.value_label.config(text="0")
            return

        # Calculate statistics
        total = len(data)
        hasil_values = [entry.get("hasil", 0) for entry in data]
        avg = sum(hasil_values) / len(hasil_values) if hasil_values else 0
        max_val = max(hasil_values) if hasil_values else 0

        # Update stat cards
        self.total_card.value_label.config(text=str(total))
        self.avg_card.value_label.config(text=f"{avg:,.1f}")
        self.max_card.value_label.config(text=f"{max_val:,.1f}")

        # Create charts
        self.create_perangkat_chart(data)
        self.create_time_chart(data)

    def create_perangkat_chart(self, data):
        """Create pie chart for perangkat distribution"""
        # Clear previous chart
        for widget in self.perangkat_chart_frame.winfo_children():
            widget.destroy()

        # Count perangkat occurrences
        perangkat_counts = Counter([entry.get("perangkat", "Unknown") for entry in data])

        if not perangkat_counts:
            ttk.Label(self.perangkat_chart_frame, text="Tidak ada data").pack()
            return

        # Create figure
        fig = Figure(figsize=(5, 4), dpi=80, facecolor='#222')
        ax = fig.add_subplot(111)

        colors = ['#3498db', '#2ecc71', '#f39c12', '#e74c3c', '#9b59b6']

        wedges, texts, autotexts = ax.pie(
            list(perangkat_counts.values()),
            labels=list(perangkat_counts.keys()),
            autopct='%1.1f%%',
            colors=colors[:len(perangkat_counts)],
            textprops={'color': 'white', 'fontsize': 9}
        )

        ax.set_facecolor('#222')
        fig.patch.set_facecolor('#222')

        # Embed in tkinter
        canvas = FigureCanvasTkAgg(fig, self.perangkat_chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=BOTH, expand=YES)

    def create_time_chart(self, data):
        """Create bar chart for time period distribution"""
        # Clear previous chart
        for widget in self.time_chart_frame.winfo_children():
            widget.destroy()

        # Count time period occurrences
        time_counts = Counter([entry.get("masa_waktu", "Unknown") for entry in data])

        if not time_counts:
            ttk.Label(self.time_chart_frame, text="Tidak ada data").pack()
            return

        # Create figure
        fig = Figure(figsize=(5, 4), dpi=80, facecolor='#222')
        ax = fig.add_subplot(111)

        labels = list(time_counts.keys())
        values = list(time_counts.values())
        colors = ['#3498db', '#2ecc71', '#f39c12']

        bars = ax.bar(range(len(labels)), values, color=colors[:len(labels)])
        ax.set_xticks(range(len(labels)))
        ax.set_xticklabels(labels, rotation=15, ha='right', fontsize=8, color='white')
        ax.set_ylabel('Jumlah', color='white', fontsize=9)
        ax.tick_params(colors='white')
        ax.set_facecolor('#222')
        fig.patch.set_facecolor('#222')

        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{int(height)}',
                   ha='center', va='bottom', color='white', fontsize=9)

        fig.tight_layout()

        # Embed in tkinter
        canvas = FigureCanvasTkAgg(fig, self.time_chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=BOTH, expand=YES)

    def load_zones_to_text(self):
        """Load zones configuration to text widget"""
        self.zones_text.delete('1.0', 'end')
        for zone, indices in ZONES.items():
            self.zones_text.insert('end', f"{zone}: {indices}\n")

    def load_time_periods_to_text(self):
        """Load time periods configuration to text widget"""
        self.time_text.delete('1.0', 'end')
        for period, percentage in TIME_PERIODS.items():
            self.time_text.insert('end', f"{period}: {percentage}\n")

    def save_settings(self):
        """Save settings to config.json"""
        try:
            # Get current config
            config = load_config()

            # Update max point
            config["max_point"] = self.max_point_var.get()

            # Parse zones from text
            zones_text = self.zones_text.get('1.0', 'end').strip()
            new_zones = {}
            for line in zones_text.split('\n'):
                if ':' in line:
                    zone_name, indices_str = line.split(':', 1)
                    zone_name = zone_name.strip()
                    # Parse list
                    indices_str = indices_str.strip().strip('[]')
                    indices = [float(x.strip()) for x in indices_str.split(',') if x.strip()]
                    new_zones[zone_name] = indices

            config["zones"] = new_zones

            # Parse time periods from text
            time_text = self.time_text.get('1.0', 'end').strip()
            new_time_periods = {}
            for line in time_text.split('\n'):
                if ':' in line:
                    period_name, percentage_str = line.split(':', 1)
                    period_name = period_name.strip()
                    percentage = float(percentage_str.strip())
                    new_time_periods[period_name] = percentage

            config["time_periods"] = new_time_periods

            # Update auto-select setting
            config["auto_select_all_indices"] = self.auto_select_enabled.get()

            # Save to file
            save_config(config)

            # Reload config
            reload_config()

            messagebox.showinfo("Sukses", "Pengaturan berhasil disimpan!\nRestart aplikasi untuk menerapkan perubahan.")

        except Exception as e:
            messagebox.showerror("Error", f"Gagal menyimpan pengaturan:\n{str(e)}")

    def reset_settings(self):
        """Reset settings to default"""
        if not messagebox.askyesno("Konfirmasi", "Reset semua pengaturan ke default?"):
            return

        default_config = {
            "max_point": 7000,
            "auto_select_all_indices": True,
            "kabupaten_kota": [
                "Kabupaten Berau",
                "Kabupaten Kutai Barat",
                "Kabupaten Kutai Kartanegara",
                "Kabupaten Kutai Timur",
                "Kabupaten Mahakam Ulu",
                "Kabupaten Paser",
                "Kabupaten Penajam Paser Utara",
                "Kota Balikpapan",
                "Kota Bontang",
                "Kota Samarinda"
            ],
            "zones": {
                "Perangkat 1 (Repeater)": [0.015, 0.022, 0.029],
                "Perangkat 2 (Base Station)": [0.010, 0.014, 0.019],
                "Perangkat 3 (HT)": [0.0009, 0.0012, 0.0015]
            },
            "time_periods": {
                "0–12 bulan": 0.33,
                "13–24 bulan": 0.67,
                ">25 bulan": 1.00
            }
        }

        save_config(default_config)
        reload_config()

        # Update UI
        self.max_point_var.set(default_config["max_point"])
        self.auto_select_enabled.set(default_config["auto_select_all_indices"])
        self.load_zones_to_text()
        self.load_time_periods_to_text()

        messagebox.showinfo("Sukses", "Pengaturan berhasil direset!")
