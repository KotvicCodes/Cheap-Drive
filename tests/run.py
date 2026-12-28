"""Run the test suite, skipping what needs the official Spread kit if it is missing.

    python3 tests/run.py
    python3 tests/run.py --require-kit   # fail instead of skipping

The kit's download went offline after the event. Without it, any test that
imports the kit is reported as skipped, never as passed.
"""
import argparse
import importlib.abc
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
REASON = "needs the official Spread kit"


class MissingKit(importlib.abc.MetaPathFinder):
    """Turn an import of the absent kit into a unittest skip."""

    def find_spec(self, name, path=None, target=None):
        if name.partition(".")[0] == "spread":
            raise unittest.SkipTest(REASON)
        return None


def kit_installed():
    # PyPI has an unrelated package called spread, so look for the starter.
    try:
        import spread.starter  # noqa: F401
    except ModuleNotFoundError as error:
        if error.name not in ("spread", "spread.starter"):
            raise  # The kit is there but broken. Skipping would hide that.
        for name in [name for name in sys.modules if name.partition(".")[0] == "spread"]:
            del sys.modules[name]
        return False
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("-v", "--verbose", action="store_true", help="name every test")
    parser.add_argument("--require-kit", action="store_true", help="fail if the kit is not installed")
    args = parser.parse_args()
    sys.path.insert(0, str(ROOT))
    installed = kit_installed()
    if not installed:
        if args.require_kit:
            parser.exit(2, "The official Spread kit is not installed.\n")
        sys.meta_path.insert(0, MissingKit())
    suite = unittest.defaultTestLoader.discover(str(ROOT / "tests"))
    result = unittest.TextTestRunner(verbosity=2 if args.verbose else 1).run(suite)
    if not installed:
        skipped = sum(reason == REASON for _, reason in result.skipped)
        print(f"Kit not installed: {skipped} test modules or tests were skipped because they need it.")
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
