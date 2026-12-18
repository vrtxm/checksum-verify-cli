import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class VerifyTests(unittest.TestCase):
    def test_manifest(self):
        script = Path(__file__).resolve().with_name("checksum_verify.py")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "file").write_bytes(b"hello")
            digest = hashlib.sha256(b"hello").hexdigest()
            manifest = root / "sums"
            manifest.write_text(f"{digest}  file\n")
            command = [sys.executable, str(script), str(manifest)]
            self.assertEqual(subprocess.run(command, cwd=root).returncode, 0)
            (root / "file").write_bytes(b"changed")
            self.assertEqual(subprocess.run(command, cwd=root).returncode, 1)
            manifest.write_text("invalid\n")
            self.assertEqual(subprocess.run(command, cwd=root, capture_output=True).returncode, 2)


if __name__ == "__main__":
    unittest.main()
