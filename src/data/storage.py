
import json
from pathlib import Path


# Store preferences.json in the same folder as this file.
PREFERENCES_FILE = Path(__file__).resolve().parent / "preferences.json"


def save_preferences(preferences, file_path=PREFERENCES_FILE):
    """Save workspace preferences to a JSON file."""
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(preferences, file, indent=4)


def load_preferences(file_path=PREFERENCES_FILE):
    """Load workspace preferences from a JSON file."""
    if not Path(file_path).exists():
        return {}

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            preferences = json.load(file)

        if isinstance(preferences, dict):
            return preferences

        return {}

    except json.JSONDecodeError:
        return {}
