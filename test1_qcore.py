# Bloque P1
import unittest
from approx1_q230 import PI_4, sincos_octant_q230
from qcore import eval_phase, run_gpt

class Test1QCore(unittest.TestCase):
    def test_octant_ulp(self):
        for step in range(257):
            u = (PI_4 * step) >> 8
            gs, gc = sincos_octant_q230(u)
            rs, rc, _ = eval_phase(u)
            self.assertLessEqual(abs(gs - rs), 2)
            self.assertLessEqual(abs(gc - rc), 2)
# Bloque P2
    def test_gpt_marginals(self):
        res = run_gpt(n_rounds=2000, seed=42)
        self.assertLess(abs(res["p_equal"] - (3.5 / 6.0)), 0.04)
        self.assertLess(abs(res["marg_a"] - 0.5), 0.05)
        self.assertLess(abs(res["marg_b"] - 0.5), 0.05)

if __name__ == "__main__":
    unittest.main()
