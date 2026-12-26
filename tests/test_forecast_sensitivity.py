import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from forecast_sensitivity import Scenario, sensitivity_table

class TestForecastSensitivity(unittest.TestCase):
    def test_baseline_multiplier(self):
        self.assertEqual(Scenario("base", 13, 1.0).adjusted_months(), 13)
    def test_faster_progress_shortens_gap(self):
        self.assertEqual(Scenario("fast", 13, 2.0).adjusted_months(), 6.5)
    def test_table_rounds_values(self):
        self.assertEqual(sensitivity_table(13, [0.5, 4.0]), [{"multiplier":0.5,"adjusted_months":26.0},{"multiplier":4.0,"adjusted_months":3.25}])
    def test_invalid_multiplier(self):
        with self.assertRaises(ValueError):
            Scenario("bad", 13, 0).adjusted_months()

if __name__ == "__main__":
    unittest.main()
