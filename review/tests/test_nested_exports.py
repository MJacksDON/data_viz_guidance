"""Exercise the corrected export with synthetic temporary inputs only.

The fixtures are not Census data. No fixture or generated figure is published.
"""
import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "ACS_Examples_Builder/examples/python/03_components/nested_categories.py"
B = [f"B03002_{i:03d}E" for i in list(range(1, 10)) + [12]]
D = [f"DP03_{i:04d}E" for i in range(95, 100)]


def fixture():
    values = [1000, 700, 300, 100, 50, 20, 100, 80, 50, 300]
    return {"NAME": "Synthetic A", "year": 2024,
            **dict(zip(B, values)), **dict(zip(D, [900, 800, 600, 300, 100]))}


class NestedExportTests(unittest.TestCase):
    def execute(self, folder, record, output_name):
        input_file = folder / (output_name + "_input.csv")
        with input_file.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(record))
            writer.writeheader()
            writer.writerow(record)
        out = folder / output_name
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), "--source", "csv", "--input-file", str(input_file),
             "--states", "Synthetic A", "--out", str(out)],
            capture_output=True, text=True, timeout=90)
        return proc, out

    def test_raw_counts_survive_export_and_can_be_replayed(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            source = fixture()
            proc, out = self.execute(folder, source, "first")
            self.assertEqual(proc.returncode, 0, proc.stderr)
            with (out / "nested_categories_acs.csv").open(newline="", encoding="utf-8") as stream:
                saved = next(csv.DictReader(stream))
            for key in B + D + ["year"]:
                self.assertEqual(float(saved[key]), source[key], key)
            self.assertAlmostEqual(float(saved["not_hispanic_pct"]), 70)
            self.assertAlmostEqual(float(saved["hispanic_pct"]), 30)
            self.assertAlmostEqual(float(saved["overlap_count_derived"]), 100)
            proc2, out2 = self.execute(folder, saved, "second")
            self.assertEqual(proc2.returncode, 0, proc2.stderr)
            with (out2 / "nested_categories_acs.csv").open(newline="", encoding="utf-8") as stream:
                replay = next(csv.DictReader(stream))
            self.assertEqual(saved, replay)

    def test_inconsistent_origin_partition_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            source = fixture()
            source["B03002_002E"] = 701
            proc, out = self.execute(Path(directory), source, "invalid")
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("origin groups do not sum to total", proc.stderr)
            self.assertFalse((out / "nested_categories_acs.csv").exists())


if __name__ == "__main__":
    unittest.main()
