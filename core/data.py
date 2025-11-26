"""
Data definitions for the application.
Contains zones, indices, and time periods.
"""
import json
import os

def load_config():
    """Load configuration from config.json"""
    config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config.json")
    try:
        with open(config_path, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        # Default values if config file doesn't exist or is invalid
        return {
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

def save_config(config):
    """Save configuration to config.json"""
    config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config.json")
    with open(config_path, 'w') as f:
        json.dump(config, f, indent=4)

# Load configuration
_config = load_config()

ZONES = _config["zones"]
TIME_PERIODS = _config["time_periods"]
MAX_POINT = _config["max_point"]
KABUPATEN_KOTA = _config.get("kabupaten_kota", [])
AUTO_SELECT_ALL_INDICES = _config.get("auto_select_all_indices", True)

def reload_config():
    """Reload configuration from file"""
    global ZONES, TIME_PERIODS, MAX_POINT, KABUPATEN_KOTA, AUTO_SELECT_ALL_INDICES, _config
    _config = load_config()
    ZONES = _config["zones"]
    TIME_PERIODS = _config["time_periods"]
    MAX_POINT = _config["max_point"]
    KABUPATEN_KOTA = _config.get("kabupaten_kota", [])
    AUTO_SELECT_ALL_INDICES = _config.get("auto_select_all_indices", True)

