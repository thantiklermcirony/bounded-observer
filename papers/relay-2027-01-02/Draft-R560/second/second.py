"""Independent floating-point cross-check, using only NumPy and reference code."""
import os
from pathlib import Path
import sys

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
sys.dont_write_bytecode = True
here = Path(__file__).resolve().parent
for base in (here, here.parent, here.parent / "R560-gap"):
    if (base / "reference" / "far_spin.py").exists():
        sys.path.insert(0, str(base / "reference"))
        break
import numpy as np
import far_spin as F

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
F.doors(5)
G = F.S.tables(5)
F.S.KIND.update(G=G, pairs=True)


def energy(z):
    """Dense four-state sign calculation, no determinant reduction."""
    a = np.zeros((len(z), 4, 4), complex)
    a[:, :2, 2:] = np.einsum('xi,ijk->xjk', z, G)
    a[:, 2:, :2] = a[:, :2, 2:].conj().transpose(0, 2, 1)
    gamma = np.array([1., 1., -1., -1.])
    a[:, np.arange(4), np.arange(4)] = (2 - 3 * abs(z.mean(1))**2)[:, None] * gamma
    w, v = np.linalg.eigh(a)
    assert abs(w).min() >= .3 - 1e-12
    sign = (v * np.sign(w)[:, None, :]) @ v.conj().transpose(0, 2, 1)
    c = 2.05 * np.eye(4) + sign * (gamma + gamma[:, None])
    lam = np.linalg.eigvalsh(c)
    assert lam.min() > 0
    return -.5 * np.log(lam).sum(axis=1)


def check_prices():
    rng = np.random.default_rng(860)
    for q in (5, 8, 10):
        beta = 2.75 * q
        z = np.exp(2j * np.pi * rng.integers(0, 15, (q, 5)) / 15)
        z[-1] = z[0]  # Keep a repeated record.
        pair = (z[:, None, :] * z.conj()[None, :, :]).reshape(-1, 5)
        predicted = energy(pair).mean() - 10 * beta / q
        left, right = [np.linalg.qr(rng.standard_normal((q, q)) +
                       1j * rng.standard_normal((q, q)))[0] for _ in range(2)]
        u = np.array([left @ np.diag(row) @ right for row in z.T])
        actual = F.price(u, beta, 1, .05) / q**2
        assert abs(predicted - actual) < 2e-11
        print(f"q={q} dense raw price per pair = {actual:.9f}, block agreement within 2e-11")


def check_grid():
    coords = np.indices((15,) * 4).reshape(4, -1).T
    z = np.exp(2j * np.pi * np.c_[np.zeros(len(coords)), coords] / 15)
    all_cost = energy(z)
    a, b = all_cost.mean(), all_cost[coords[:, 0] % 3 == 0].mean()
    for value, lo in ((a, -2304166317392), (b, -2304186154110), (b-a, -19836718)):
        assert lo < value * 1e12 < lo + 1
    print(f"{len(z)} blocks, full {a:.13f}, restricted {b:.13f}, delta {b-a:.13f}")


def test_jump():
    # q=10. Three constant spectators, five nonconstant spectators, two mixed states.
    k = [0, 0, 0, 1, 1, 2, 3, 4]
    def system(u):
        r, s = np.sqrt(1-u), np.sqrt(u)
        doors = []
        for t in np.exp(2j * np.pi * np.arange(5) / 5):
            d = np.diag([r, r] + [t ** n for n in k])
            d[0, 1], d[1, 0] = -s / t, s * t
            doors.append(d)
        return np.array(doors)
    def logdet(u):
        doors = system(u)
        stats = F.look(doors)
        assert stats[0] > .9 and stats[1] < .2 and stats[3] < .25
        _, _, _, w, _, _, c, *_ = F.parts(doors, .05)
        assert (abs(w) < 1e-3).sum() == 24
        assert abs(w[abs(w) >= 1e-3]).min() > .6
        return np.linalg.slogdet(c)[1]
    for eps in (1e-5, 1e-7, 1e-9):
        jump = logdet(1/3+eps) - logdet(1/3-eps)
        assert abs(jump - 24*np.log(81)) < 2000 * eps
        print(f"q=10 log det jump across +/-{eps:.0e} = {jump:.8f}, limit {24*np.log(81):.8f}")


if __name__ == "__main__":
    check_prices()
    check_grid()
    test_jump()
