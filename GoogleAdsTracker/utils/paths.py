from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[2]

DATABASE_DIR = ROOT_DIR / "Database"
DATABASE_PATH = DATABASE_DIR / "tracker.db"
LOGS_DIR = ROOT_DIR / "Logs"
SETTINGS_DIR = ROOT_DIR / "Settings"
SETTINGS_PATH = SETTINGS_DIR / "settings.json"
