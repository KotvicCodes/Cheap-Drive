import argparse
from contextlib import redirect_stderr, redirect_stdout
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from capture import Journal
import demo
from money import euro_cents
from week_report import analyze

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / ".cache" / "tmp"
CACHE.mkdir(parents=True, exist_ok=True)


class DemoTests(unittest.TestCase):
    def play(self, **prices):
        stream = io.StringIO()
        score = demo.play_demo(Journal(stream), **prices)
        return score, stream.getvalue()

    def test_order_runs_from_quote_to_payment(self):
        score, trace = self.play()
        model = analyze(trace.encode())
        kinds = [entry["event"]["kind"] for entry in model["timeline"] if "event" in entry]
        self.assertEqual(kinds, ["price_request", "order_won", "gig_booked", "gig_started",
                                 "picked_up", "delivered", "ledger", "ledger"])
        self.assertTrue(model["integrity"]["verifiedEnd"])
        self.assertEqual(model["reconciliation"]["status"], "matches")
        # The script has no map, roster or reveal. Nothing else may be missing.
        self.assertEqual({item["code"] for item in model["diagnostics"]},
                         {"unavailable_map", "unavailable_roster", "unavailable_reveal"})
        self.assertEqual(score["marginCents"], -5_000)
        self.assertEqual(score["onTimeShare"], 1.0)

    def test_prices_reach_the_ledger(self):
        score, trace = self.play(dealer_cents=40_000, driver_cents=17_500)
        self.assertEqual(score["marginCents"], 22_500)
        self.assertEqual([line["cents"] for line in analyze(trace.encode())["ledger"]], [40_000, -17_500])

    def test_every_action_is_accepted(self):
        _, trace = self.play()
        records = [json.loads(line) for line in trace.splitlines()]
        results = [result for record in records if record["type"] == "advance_batch"
                   for result in record["response"]["results"]]
        self.assertEqual([result["ok"] for result in results], [True, True])

    def test_command_needs_only_the_standard_library(self):
        with tempfile.TemporaryDirectory(dir=CACHE) as directory:
            report = Path(directory) / "week.html"
            # -S hides site-packages, including any installed kit.
            run = subprocess.run([sys.executable, "-S", str(ROOT / "demo.py"), "--dealer-price", "400",
                                  "--driver-fee", "175", "--output", str(report)],
                                 capture_output=True, encoding="utf-8", cwd=directory,
                                 env={"PYTHONIOENCODING": "utf-8"})
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertIn("You made €225.00", run.stdout)
            self.assertIn("demo-order", report.read_text(encoding="utf-8"))
            self.assertTrue(report.with_suffix(".jsonl").exists())

    def test_existing_files_are_never_overwritten(self):
        with tempfile.TemporaryDirectory(dir=CACHE) as directory:
            for name in ("week.html", "week.jsonl"):
                with self.subTest(name=name):
                    existing = Path(directory) / name
                    existing.write_text("keep")
                    arguments = ["demo.py", "--output", str(Path(directory) / "week.html")]
                    with patch.object(sys, "argv", arguments), redirect_stdout(io.StringIO()), \
                            redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                        demo.main()
                    self.assertEqual([path.name for path in Path(directory).iterdir()], [name])
                    self.assertEqual(existing.read_text(), "keep")
                    existing.unlink()

    def test_amounts_print_exactly(self):
        for cents, text in ((0, "€0.00"), (5, "€0.05"), (123_456, "€1,234.56"),
                            (9_007_199_254_740_990, "€90,071,992,547,409.90")):
            with self.subTest(cents=cents):
                self.assertEqual(demo.euros(cents), text)

    def test_exact_currency_and_invalid_inputs(self):
        self.assertEqual(euro_cents("312.34"), 31_234)
        for value in ("0", "-10", "1.001", "NaN", "Infinity", "bad", "1e100"):
            with self.subTest(value=value), self.assertRaises(argparse.ArgumentTypeError):
                euro_cents(value)


if __name__ == "__main__":
    unittest.main()
