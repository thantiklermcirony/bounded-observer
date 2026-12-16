"""Checks for PREDICTION.md. Run: python check_fermions.py (needs numpy)."""
import itertools
from fractions import Fraction as F
import numpy as np


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, name


# Two fermion modes, in matrices. Only parity-even quantities are observable.
I, X, Y, Z = np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1.0, -1.0])
s = (X + 1j * Y) / 2
cA, cB = np.kron(s, I), np.kron(Z, s)
anti = lambda p, q: p @ q + q @ p
report("modes anticommute", np.allclose(anti(cA, cB), 0) and np.allclose(anti(cA, cA.conj().T), np.eye(4)), "ok")
P = np.kron(Z, Z)
paulis = [np.kron(a, b) for a in (I, X, Y, Z) for b in (I, X, Y, Z)]
whole = sum(np.allclose(P @ m, m @ P) for m in paulis)
nA, nB = cA.conj().T @ cA, cB.conj().T @ cB
local = np.linalg.matrix_rank(np.array([m.ravel() for m in (np.eye(4), nA, nB, nA @ nB)]))
report("whole exceeds its overlaps", (whole, local) == (8, 4), f"whole {whole}, joint local readings {local}")

# Two different pure wholes that no joint local reading separates.
plus, minus = np.array([0, 1, 1, 0]) / np.sqrt(2), np.array([0, 1, -1, 0]) / np.sqrt(2)
hop = cA.conj().T @ cB + cB.conj().T @ cA
ev = lambda v, m: (v.conj() @ m @ v).real
same = max(abs(ev(plus, m) - ev(minus, m)) for m in (nA, nB, nA @ nB))
report("invisible difference", same < 1e-12 and abs(ev(plus, hop) - ev(minus, hop)) > 1.9,
       f"local difference {same:.0e}, hopping {ev(plus, hop):+.0f} versus {ev(minus, hop):+.0f}")

# Standard Model: L H is a gauge-neutral fermion. (hypercharge, SU(2) doublet count, triality, fermion number)
L, H = (F(-1, 2), 1, 0, 1), (F(1, 2), 1, 0, 0)
tot = [a + b for a, b in zip(L, H)]
report("Standard Model has a gauge-neutral fermion", tot[0] == 0 and tot[1] % 2 == 0 and tot[2] % 3 == 0 and tot[3] % 2 == 1,
       "L H: hypercharge 0, two doublets (contains a singlet), no colour, one fermion")

# Spin(10): the 2*pi rotation about one axis is -1 on the 16 and +1 on the 10.
w16 = [w for w in itertools.product((F(1, 2), F(-1, 2)), repeat=5) if sum(x < 0 for x in w) % 2 == 0]
w10 = [tuple(sg if i == k else 0 for i in range(5)) for k in range(5) for sg in (1, -1)]
phase = lambda w: 1 if F(w[0]).denominator == 1 else -1
w126 = [tuple(a + b for a, b in zip(p, q)) for p in w16 for q in w16]
report("Spin(10) contains fermion parity", len(w16) == 16 and {phase(w) for w in w16} == {-1}
       and {phase(w) for w in w10} == {1} and {phase(w) for w in w126} == {1}, "16: -1; 10 and 16x16 (hence 126): +1")

# On Standard Model fields that element is (-1)^(3(B-L)).
BL = {"Q": F(1, 3), "u": F(1, 3), "d": F(1, 3), "L": F(-1), "e": F(-1), "nu": F(-1), "H": F(0), "gauge": F(0)}
ferm = {"Q", "u", "d", "L", "e", "nu"}
report("equals matter parity", all((-1) ** int(3 * q) == (-1 if f in ferm else 1) for f, q in BL.items()), "all fields")
