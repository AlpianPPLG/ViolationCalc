#!/usr/bin/env python3
"""
Migration script to add kabupaten_kota field to existing data
"""
import json
import os

def migrate_add_kabupaten():
    """Add kabupaten_kota field to existing data entries"""
    data_file = "data/data.json"

    if not os.path.exists(data_file):
        print("No data file found, nothing to migrate.")
        return

    # Read existing data
    with open(data_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Migrate each entry
    migrated_count = 0
    for entry in data:
        if "kabupaten_kota" not in entry:
            # Add kabupaten_kota field with default value
            entry["kabupaten_kota"] = "-"
            migrated_count += 1

    # Save migrated data
    with open(data_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    print(f"Migration completed! Added kabupaten_kota field to {migrated_count} entries.")
    print("All entries now have kabupaten_kota field.")

if __name__ == "__main__":
    migrate_add_kabupaten()
