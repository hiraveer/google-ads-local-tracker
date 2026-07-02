import json

from GoogleAdsTracker.database.schema import DEFAULT_SETTINGS
from GoogleAdsTracker.utils.paths import SETTINGS_DIR, SETTINGS_PATH


def load_settings() -> dict[str, str]:
    SETTINGS_DIR.mkdir(parents=True, exist_ok=True)

    if not SETTINGS_PATH.exists():
        SETTINGS_PATH.write_text(
            json.dumps(DEFAULT_SETTINGS, indent=4),
            encoding="utf-8",
        )

    with SETTINGS_PATH.open("r", encoding="utf-8") as settings_file:
        return json.load(settings_file)
