import tempfile
import unittest
from pathlib import Path
from src.file_organizer import organize_files


class TestFileOrganizer(unittest.TestCase):

    def test_preview_keeps_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            file = Path(tmp) / "photo.jpg"
            file.write_text("test")

            organize_files(tmp)

            self.assertTrue(file.exists())

    def test_execute_moves_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            file = Path(tmp) / "photo.jpg"
            file.write_text("test")

            organize_files(tmp, execute=True)

            destination = Path(tmp) / "jpg" / "photo.jpg"
            self.assertTrue(destination.exists())
            self.assertFalse(file.exists())


if __name__ == "__main__":
    unittest.main()
