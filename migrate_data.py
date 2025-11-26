#!/usr/bin/env python3
"""
Migration script to convert zona to perangkat in existing data
"""
import json
import os

def migrate_data():
    """Migrate zona to perangkat in data.json"""
    data_file = "data/data.json"

    if not os.path.exists(data_file):
        print("No data file found, nothing to migrate.")
        return

    # Read existing data
    with open(data_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Map old zona names to new perangkat names
    zona_to_perangkat = {
        "Zona 1 (Repeater)": "Perangkat 1 (Repeater)",
        "Zona 2 (Base Station)": "Perangkat 2 (Base Station)",
        "Zona 3 (HT)": "Perangkat 3 (HT)"
    }

    # Migrate each entry
    migrated_count = 0
    for entry in data:
        if "zona" in entry:
            # Convert zona to perangkat
            old_zona = entry["zona"]
            entry["perangkat"] = zona_to_perangkat.get(old_zona, old_zona)
            del entry["zona"]
            migrated_count += 1
        elif "perangkat" not in entry and "zona" not in entry:
            # Add perangkat field if it doesn't exist
            entry["perangkat"] = "Perangkat 1 (Repeater)"  # Default value
            migrated_count += 1

    # Save migrated data
    with open(data_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    print(f"Migration completed! Updated {migrated_count} entries.")
    print("Zona -> Perangkat migration successful.")

if __name__ == "__main__":
    migrate_data()
