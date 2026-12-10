# Bloque P1
from qcore import SCALE

PI_4 = 843314857
C3 = -178956971
C5 = 8947849
C7 = -213044
C9 = 2959
D2 = -536870912
D4 = 44739243
D6 = -1491308
D8 = 26631
D10 = -296

def qmul(a: int, b: int) -> int:
    prod = a * b
    half = 1 << 29
    return (prod + half) >> 30 if prod >= 0 else -((-prod + half) >> 30)
# Bloque P2
def sincos_octant_q230(u_raw: int) -> tuple[int, int]:
    u2 = qmul(u_raw, u_raw)
    s_poly = C7 + qmul(u2, C9)
    s_poly = C5 + qmul(u2, s_poly)
    s_poly = C3 + qmul(u2, s_poly)
    s = u_raw + qmul(u_raw, qmul(u2, s_poly))
    c_poly = D8 + qmul(u2, D10)
    c_poly = D6 + qmul(u2, c_poly)
    c_poly = D4 + qmul(u2, c_poly)
    c_poly = D2 + qmul(u2, c_poly)
    c = SCALE + qmul(u2, c_poly)
    return s, c
# Bloque P3
def sincos_octant_idx(octant: int, u_raw: int) -> tuple[int, int]:
    su, cu = sincos_octant_q230(u_raw)
    table = (
        (su, cu),
        (cu, su),
        (cu, -su),
        (su, -cu),
        (-su, -cu),
        (-cu, -su),
        (-cu, su),
        (-su, cu),
    )
    return table[octant & 7]
# Bloque P4
def sincos_q230(x_raw: int) -> tuple[int, int]:
    neg = x_raw < 0
    ax = -x_raw if neg else x_raw
    octant = (ax // PI_4) & 7
    r = ax % PI_4
    u_raw = (PI_4 - r) if (octant & 1) else r
    s, c = sincos_octant_idx(octant, u_raw)
    return (-s if neg else s), c
