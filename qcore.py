# Bloque P1
import math
import random

SCALE = 1 << 30
INT32_MIN = -(1 << 31)
INT32_MAX = (1 << 31) - 1
ANGLES_RAD = (0.0, math.pi / 6.0, math.pi / 3.0)
DISTINCT_PAIRS = tuple(
    (a, b) for a in ANGLES_RAD for b in ANGLES_RAD if a != b
)

def to_q230(val: float) -> tuple[int, int]:
    if math.isnan(val):
        return 0, 1
    scaled = int(round(val * SCALE))
    if scaled > INT32_MAX:
        return INT32_MAX, 1
    if scaled < INT32_MIN:
        return INT32_MIN, 1
    return scaled, 0
# Bloque P2
def eval_phase(x_raw: int) -> tuple[int, int, int]:
    x = x_raw / SCALE
    s, os_ = to_q230(math.sin(x))
    c, oc_ = to_q230(math.cos(x))
    return s, c, os_ | oc_

def run_gpt(n_rounds: int = 2000, seed: int = 42) -> dict:
    rng = random.Random(seed)
    eq_hits = sum_a = sum_b = 0
    for _ in range(n_rounds):
        ta, tb = rng.choice(DISTINCT_PAIRS)
        p_eq = math.cos(ta - tb) ** 2
        a = 1 if rng.random() < 0.5 else 0
        b = a if rng.random() < p_eq else (1 - a)
        eq_hits += int(a == b)
        sum_a += a
        sum_b += b
    return {
        "p_equal": eq_hits / n_rounds,
        "marg_a": sum_a / n_rounds,
        "marg_b": sum_b / n_rounds,
    }
