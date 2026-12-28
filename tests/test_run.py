"""The runner may skip kit tests only when the kit is really absent."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / ".cache" / "tmp"
CACHE.mkdir(parents=True, exist_ok=True)


class KitDetectionTests(unittest.TestCase):
    def detect(self, **files):
        """Look for a kit made of these spread/<name>.py files, ignoring any real one."""
        with tempfile.TemporaryDirectory(dir=CACHE) as directory:
            for name, source in files.items():
                path = Path(directory) / "spread" / f"{name}.py"
                path.parent.mkdir(exist_ok=True)
                path.write_text(source)
            code = "import sys; sys.path[:0] = sys.argv[1:]; import run; print(run.kit_installed())"
            return subprocess.run([sys.executable, "-S", "-c", code, directory, str(ROOT / "tests")],
                                  capture_output=True, encoding="utf-8")

    def test_missing_kit_is_absent(self):
        self.assertEqual(self.detect().stdout.strip(), "False")

    def test_unrelated_package_is_absent(self):
        self.assertEqual(self.detect(__init__="").stdout.strip(), "False")

    def test_working_kit_is_installed(self):
        self.assertEqual(self.detect(__init__="", starter="").stdout.strip(), "True")

    def test_broken_kit_is_an_error(self):
        for source in ("import absent_dependency", "from spread import absent_name", "raise ImportError"):
            with self.subTest(source=source):
                result = self.detect(__init__="", starter=source)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("ImportError" if "absent_dep" not in source else "ModuleNotFoundError", result.stderr)


if __name__ == "__main__":
    unittest.main()
