"""R481. Exact finite-clock checks. Run with Python -B and assertions enabled."""
from math import isqrt
import os
from pathlib import Path
from random import Random
import sys

sys.dont_write_bytecode = True
for var in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[var] = "1"
import numpy as np

root = Path(__file__).resolve().parent.parent
previous = root / "Draft-R480"
if not previous.is_dir():
    previous = root / "R480-probe"
sys.path.insert(0, str(previous))
from turn import channel

P = 65537
I = 256


def rank(a):
    """Eliminate in the prime field. A single update uses products below P**2."""
    a = np.asarray(a, dtype=np.int64) % P
    n = 0
    for j in range(a.shape[1]):
        rows = np.flatnonzero(a[n:, j])
        if not rows.size:
            continue
        k = n + rows[0]
        a[[n, k]] = a[[k, n]]
        a[n, j:] = (a[n, j:] * pow(int(a[n, j]), -1, P)) % P
        a[n+1:, j:] = (a[n+1:, j:] - a[n+1:, j:j+1] * a[n, j:]) % P
        n += 1
        if n == len(a):
            break
    return n


def direct(launch, d, N):
    """Ranks of launch and the full system K A_t - gamma_t I_d = 0.

    Unknowns are all rows of K followed by the N scalar amplitudes.
    This construction is independent of the three qubit constraints.
    """
    assert launch.shape[1] == d*N
    block = np.kron(np.eye(d, dtype=np.int64), launch.T)
    gamma = np.zeros((d*d*N, N), dtype=np.int64)
    t = np.arange(N)
    for j in range(d):
        gamma[j*d*N + t*d + j, t] = -1
    return rank(launch), rank(np.hstack((block, gamma))) - N


def walk():
    (a, b), den, _, _, j, _ = channel(3, 4)
    assert (5*den*13) % P and (5**2 + 12**2 == 13**2)
    step = np.asarray((a + I*b) % P, dtype=np.int64)
    j = np.asarray(j, dtype=np.int64)
    z = (5 + 12*I) * pow(13, -1, P) % P
    assert len({pow(z, t, P) for t in range(27)}) == 27
    print("R480, turn (3,4)/5, ratio (5+12i)/13, first 27 clock rays distinct")
    for spin, v in enumerate([j[:, :2], j[:, 2:], (j[:, :2] - I*j[:, 2:]) % P], 1):
        cols = []
        for _ in range(28):
            cols.append(v)
            v = step @ v % P

        def pair(times, clock=False):
            samples = [np.vstack((cols[t], pow(z, t, P)*cols[t] % P))
                       if clock else cols[t] for t in times]
            launch = np.hstack(samples)
            x, y = launch[:, ::2], launch[:, 1::2]
            blank = np.zeros_like(x)
            h = np.block([[y, blank, x], [blank, x, -y]])
            ranks = rank(launch), rank(h)
            assert direct(launch, 2, len(samples)) == ranks
            return ranks

        baseline = [pair(range(n)) for n in (13, 14)]
        even = [pair(range(0, 2*n, 2)) for n in (13, 14)]
        joint = [pair(range(n), True) for n in (26, 27)]
        assert baseline == even == [(20, 39), (20, 40)]
        assert joint == [(40, 78), (40, 80)]
        for skip in range(15):
            assert pair(t for t in range(15) if t != skip) == (20, 40)
        print("spin", spin, "ordinary", baseline, "even", even, "joint", joint,
              "15/15 deletions give (20, 40)")


def witness(d, D, m, widths):
    """A rational unit phase (1+iu)/(1-iu) reduces to each chosen field point."""
    rng = Random(4810000 + 10000*d + 100*D + m)

    def phase():
        while True:
            u = rng.randrange(1, P)
            if (1 - I*u)*(1 + I*u) % P:
                return (1 + I*u)*pow(1 - I*u, -1, P) % P

    while True:
        z = [phase() for _ in range(D)]
        w = [phase() for _ in range(m)]
        points = np.array([x*y % P for x in z for y in w], dtype=np.int64)
        if len(set(points)) == D*m:
            break
    rows = np.array([[rng.randrange(-83, 84) for _ in range(d)] for _ in z],
                    dtype=np.int64)
    assert rank(rows) == d
    block = np.repeat(rows, m, axis=0)
    launches = []
    for _ in range(max(widths)):
        launches.append(block)
        block = (points[:, None] * block) % P
    for N in widths:
        r, h = direct(np.hstack(launches[:N]), d, N)
        assert r == min(d*N, D*m), (d, D, m, N, r)
        if d == D:
            g = min(N, max(0, d*m - (d-1)*N))
            assert h == d*r - g, (d, D, m, N, r, h)
        else:
            assert h == min((d*d-1)*N, d*D*m), (d, D, m, N, r, h)
        allowed = (3*N < 2*m*D if d == 2 and D >= 3 else (d-1)*N < d*m)
        assert (d*r > h) == allowed


def generic():
    # All residues of D mod 2 and 3, including both nontrivial interpolation cases.
    count = 0
    for D in range(3, 10):
        for m in range(1, 7):
            n = (2*D*m - 1)//3
            widths = sorted({1, n, n+1, D*m//2, D*m//2+1})
            witness(2, D, m, widths)
            count += len(widths)
    print("qubit witnesses, D=3..9, m=1..6,", count, "rank pairs")
    for extra in (0, 1):
        count = 0
        for d in range(2, 6):
            for m in range(1, 7):
                n = (d*m - 1)//(d-1)
                widths = sorted({m, n, n+1})
                witness(d, d+extra, m, widths)
                count += len(widths)
        print("D=d+" + str(extra) + ", d=2..5, m=1..6,", count, "rank pairs")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    assert all(P % n for n in range(2, isqrt(P)+1)) and I*I % P == P-1
    assert 20 * P**2 < 2**63
    print("field", P, "i maps to", I)
    walk()
    generic()
