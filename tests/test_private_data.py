from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCANNER = Path(__file__).resolve().parents[1] / "scripts/check_private_data.py"


class PrivateDataTest(unittest.TestCase):
    def scan(self, text):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "skill.md"
            path.write_text(text, encoding="utf-8")
            return subprocess.run([sys.executable, str(SCANNER), str(path)],
                                  capture_output=True, text=True)

    def test_reports_real_looking_values(self):
        result = self.scan("Contact ali@client.tn\n"  # private-data: ok
                           "MF 1234567/A/A/M/000\n"  # private-data: ok
                           "IBAN TN59 1000 6035 1835 9847 8831\n"  # private-data: ok
                           "Server 192.168.1.10\n")  # private-data: ok
        self.assertEqual(result.returncode, 1)
        for label in ("email address", "Tunisian tax ID", "IBAN", "private IP address"):
            self.assertIn(label, result.stdout)

    def test_accepts_invented_data_and_versions(self):
        result = self.scan("Contact compta@example.tn\n"
                           "Module version 18.0.1.0.0\n"
                           "Real-looking but accepted 1234567AAM000 private-data: ok\n")
        self.assertEqual(result.returncode, 0, result.stdout)


if __name__ == "__main__":
    unittest.main()
