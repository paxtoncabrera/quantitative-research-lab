import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
import pandas as pd
from lab import run
from models.time_series import clean, summarize


class LabTests(unittest.TestCase):
    def setUp(self):
        self.raw = pd.DataFrame(dict(date=["2025-01-04", "2025-01-01", "2025-01-02"],
                                     value=[7., 1., 3.]))

    def test_spacing_and_order(self):
        df = clean(self.raw)
        self.assertEqual(df.value.tolist(), [1, 3, 7])
        self.assertEqual(summarize(df)["slope_per_day"], 2)
        self.assertAlmostEqual(df.mean_3.iloc[-1], 11/3)
        self.assertTrue(df.mean_3.iloc[:2].isna().all())

    def test_invalid(self):
        for column, value in [("date", "2025-01-01"), ("date", "bad"),
                              ("value", float("inf")), ("value", None)]:
            with self.subTest(column=column, value=value), self.assertRaises(ValueError):
                data = self.raw.copy()
                data.loc[0, column] = value
                clean(data)

    def test_outputs(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "input.csv"
            self.raw.to_csv(source, index=False)
            original = source.read_bytes()
            self.assertEqual(run(source, root)["count"], 3)
            self.assertEqual(original, source.read_bytes())
            for path in ["data/processed/input.csv", "reports/input.json", "reports/input.png"]:
                self.assertGreater((root / path).stat().st_size, 0)
