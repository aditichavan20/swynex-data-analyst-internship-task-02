import sys
from pathlib import Path
import unittest
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from analyze_sales import prepare_analysis

class TestSalesAnalysis(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = pd.read_csv(ROOT / "data" / "processed" / "retail-sales-clean.csv")

    def test_normal_input_totals(self):
        result = prepare_analysis(self.data)
        self.assertEqual(len(result), 483)
        self.assertEqual(int(result["returned"].sum()), 39)
        self.assertAlmostEqual(result["net_sales"].sum(), 699180.00, places=2)
        self.assertAlmostEqual(result["gross_profit"].sum(), 244662.88, places=2)

    def test_empty_input_rejected(self):
        with self.assertRaisesRegex(ValueError, "Input dataset is empty"):
            prepare_analysis(self.data.iloc[0:0])

    def test_invalid_return_flag_rejected(self):
        bad = self.data.head(1).copy()
        bad.loc[bad.index[0], "returned"] = 2
        with self.assertRaisesRegex(ValueError, "returned must contain only 0 or 1"):
            prepare_analysis(bad)

if __name__ == "__main__":
    unittest.main(verbosity=2)
