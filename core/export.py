"""
Export module for generating Excel reports.
"""
import pandas as pd
from datetime import datetime
import os
import json

def export_to_excel(data_list, filename=None):
    """
    Export data to Excel file using pandas.

    Args:
        data_list: List of dictionaries containing calculation data
        filename: Optional custom filename

    Returns:
        str: Path to the created file
    """
    if not data_list:
        raise ValueError("Tidak ada data untuk diekspor")

    # Create DataFrame
    df = pd.DataFrame(data_list)

    # Reorder columns for better readability
    column_order = [
        'timestamp', 'nama_pelanggar', 'lokasi', 'kabupaten_kota', 'perangkat',
        'indeks', 'masa_waktu', 'persentase', 'max_point',
        'hasil', 'keterangan'
    ]

    # Only include columns that exist in the data
    available_columns = [col for col in column_order if col in df.columns]
    df = df[available_columns]

    # Rename columns to Indonesian
    column_names = {
        'timestamp': 'Tanggal & Waktu',
        'nama_pelanggar': 'Nama Pelanggar',
        'lokasi': 'Lokasi/Site ID',
        'kabupaten_kota': 'Kabupaten/Kota',
        'perangkat': 'Perangkat',
        'indeks': 'Indeks',
        'masa_waktu': 'Masa Waktu',
        'persentase': 'Persentase',
        'max_point': 'Max Point',
        'hasil': 'Poin Pelanggaran',
        'keterangan': 'Keterangan'
    }
    df.rename(columns=column_names, inplace=True)

    # Generate filename
    if not filename:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"Laporan_Pelanggaran_{timestamp}.xlsx"

    # Ensure exports directory exists
    export_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "exports")
    os.makedirs(export_dir, exist_ok=True)

    filepath = os.path.join(export_dir, filename)

    # Export to Excel with formatting
    with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Riwayat Pelanggaran')

        # Get the worksheet
        worksheet = writer.sheets['Riwayat Pelanggaran']

        # Auto-adjust column widths
        for idx, col in enumerate(df.columns):
            max_length = max(
                df[col].astype(str).apply(len).max(),
                len(str(col))
            ) + 2
            worksheet.column_dimensions[chr(65 + idx)].width = min(max_length, 50)

    return filepath

def load_history_data():
    """Load history data from data.json"""
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "data.json")

    if not os.path.exists(data_path):
        return []

    try:
        with open(data_path, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_history_data(data_list):
    """Save history data to data.json"""
    data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
    os.makedirs(data_dir, exist_ok=True)

    data_path = os.path.join(data_dir, "data.json")

    with open(data_path, 'w') as f:
        json.dump(data_list, f, indent=4)

def delete_history_entry(index):
    """Delete a specific entry from history"""
    data = load_history_data()
    if 0 <= index < len(data):
        data.pop(index)
        save_history_data(data)
        return True
    return False
