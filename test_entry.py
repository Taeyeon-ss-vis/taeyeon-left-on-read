import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent


class EntryTest(unittest.TestCase):
    def test_writes_one_utf8_line_to_clean_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, ENTRY_OUTPUT_DIR=tmp)
            subprocess.run(
                [sys.executable, str(REPO / "main.py")],
                check=True,
                env=env,
                capture_output=True,
                text=True,
            )
            raw = (Path(tmp) / "entry.txt").read_bytes()
            text = raw.decode("utf-8")
            lines = text.splitlines()
            self.assertEqual(len(lines), 1)
            self.assertTrue(text.endswith("\n"))
            self.assertNotIn("\n\n", text)
            line = lines[0]
            self.assertGreaterEqual(len(line), 1)
            self.assertLessEqual(len(line), 240)
            self.assertEqual(line.count(". "), 0)
            self.assertTrue(line.endswith("."))
            self.assertIn("smartwatch", line)
            self.assertIn("Greg", line)
            print(f"entry chars={len(line)} bytes={len(line.encode('utf-8'))}")


if __name__ == "__main__":
    unittest.main()
