# Bloque P1
import unittest
from qcore import SCALE, eval_phase, run_gpt

class TestQCore(unittest.TestCase):
    def test_phase_zero_and_half(self):
        self.assertEqual(eval_phase(0), (0, SCALE, 0))
        s, c, ovf = eval_phase(SCALE >> 1)
        self.assertEqual(ovf, 0)
        self.assertLess(abs(s / SCALE - 0.4794255386), 1e-8)
        self.assertLess(abs(c / SCALE - 0.8775825619), 1e-8)

    def test_gpt_wigner_margin(self):
        res = run_gpt(n_rounds=2000, seed=42)
        self.assertLess(abs(res["p_equal"] - (3.5 / 6.0)), 0.04)
        self.assertLess(abs(res["marg_a"] - 0.5), 0.05)
        self.assertLess(abs(res["marg_b"] - 0.5), 0.05)

if __name__ == "__main__":
    unittest.main()
