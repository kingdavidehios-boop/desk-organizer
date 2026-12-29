
import unittest
import tempfile
from pathlib import Path

from src.data.storage import save_preferences, load_preferences


class TestStorage(unittest.TestCase):

    def test_save_and_load_preferences(self):
        preferences = {
            "desk_width": 60,
            "monitor_width": 24,
            "activity": "Programming",
            "equipment": ["Monitor", "Keyboard", "Mouse"]
        }

        with tempfile.TemporaryDirectory() as folder:
            test_file = Path(folder) / "test_preferences.json"

            save_preferences(preferences, test_file)
            loaded_preferences = load_preferences(test_file)

            self.assertEqual(loaded_preferences, preferences)


if __name__ == "__main__":
    unittest.main()
