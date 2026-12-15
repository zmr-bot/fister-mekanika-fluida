import unittest
from simulasi_fluida import solve_case

class TestFisterModel(unittest.TestCase):
    def test_reference_case_is_positive(self):
        result = solve_case(10.0, 1.0)
        self.assertGreater(result["velocity_m_s"], 0)
        self.assertGreater(result["flow_L_min"], 0)
        self.assertGreater(result["Reynolds"], 5000)

    def test_pressure_residual_is_small(self):
        result = solve_case(15.0, 2.0)
        self.assertLess(result["pressure_residual_pct"], 1e-6)

    def test_flow_increases_with_pressure_at_fixed_diameter(self):
        low = solve_case(15.0, 1.0)
        high = solve_case(15.0, 3.0)
        self.assertGreater(high["flow_L_min"], low["flow_L_min"])

    def test_flow_increases_with_diameter_at_fixed_pressure(self):
        small = solve_case(10.0, 2.0)
        large = solve_case(20.0, 2.0)
        self.assertGreater(large["flow_L_min"], small["flow_L_min"])

if __name__ == "__main__":
    unittest.main()
