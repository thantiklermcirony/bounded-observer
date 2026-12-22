"""Chapter 21. Exact integer/rational checks plus independent small matrix tests.

Python >=3.10, NumPy. Run with python -B trigger.py. The incoming q interval
is an input from ../Expanding-Clock/Certificate.md, not recalculated here.
"""
from fractions import Fraction as Q
from math import factorial, isqrt
from itertools import combinations

import numpy as np

ENERGIES = [0, 12, 4]
CH20 = [(1717, 0), (-3033, -3721), (881, -1227),
        (-4388, 383), (-524, -1670), (-5582, -4255)]
LOCAL = [(0, 0), (1, 0), (0, 0), (-1, 0), (0, 0), (-1, 0)]


def close(actual, expected, tol=2e-12):
    """Only for numerical regression tests, never used in the exact bounds."""
    np.testing.assert_allclose(actual, expected, rtol=0, atol=tol)


def pt(m):
    return m.reshape(2, 3, 2, 3).transpose(2, 1, 0, 3).reshape(6, 6)


def lower(x, digits=10):
    assert x >= 0
    whole, frac = divmod(int(10**digits*x), 10**digits)
    return f"{whole}.{frac:0{digits}d}"


def exact():
    print("Integer and rational checks")
    weights = [sum(a*a+b*b for a, b in CH20[j::3]) for j in range(3)]
    p = [Q(w, sum(weights)) for w in weights]
    assert weights == [22349322, 26108406, 51545439]
    gaps = sorted(abs(a-b) for a, b in combinations(ENERGIES, 2))
    assert gaps == [4, 8, 12]
    sums = sorted(e+f for i, e in enumerate(ENERGIES) for f in ENERGIES[i:])
    assert sums == [0, 4, 8, 12, 16, 24]
    print("Matched clock and battery energy sums, unordered pairs", sums)
    mean = sum(w*e for w, e in zip(p, ENERGIES))
    print("Ch20 battery weights", weights, "/", sum(weights), "gaps", gaps)
    print("Ch20 battery mean", mean, ">=", lower(mean))
    block2 = min(a*b/4 for a, b in combinations(p, 2))
    worst = Q(isqrt(int(block2 * 10**20)), 10**10)
    assert worst**2 <= block2 < (worst+Q(1, 10**10))**2
    print("Any missing gap gives worst-case effect error >=", lower(worst))

    # Exact branch-to-clock output, using the field indices explicitly.
    gates = [[[1, 0], [0, 1]], [[0, 1], [1, 0]], [[1, 0], [0, -1]]]
    w = [x for x, y in LOCAL]
    out = []
    for a in range(2):
        for i in range(3):
            out.append(sum(w[3*b+j]*gates[i][f][b]*gates[j][f][a]
                           for b in range(2) for j in range(3) for f in range(2)))
    assert out == [-x for x in w]  # 6 rho^Gamma w = -w
    q = Q(sum(x*y for x, y in zip(out, w)), 6*sum(x*x for x in w))
    assert q == -Q(1, 6)
    print("Local I,X,Z source q =", q, "ideal bit =", (1-q)/2)

    # The finite chain amplitude norm difference and early activation bound.
    L, d, start, stop = 4096, 4, 320, 640

    def tail(order, z):
        assert 0 <= z < order + 1
        return z**order / factorial(order) / (1 - z/(order+1))

    early = tail(d, Q(1, 2))**2
    assert early < Q(1, 100000)
    norm_bound = 2*tail(L, Q(2*stop))
    assert norm_bound < Q(1, 10**200)
    miss = Q(sum(k*k for k in range(1, d+1)), start**2)+2*norm_bound
    assert miss < Q(3, 10000)
    print("L=4096 d=4. Early crossing-side probability < 1e-5 for Jt <= 1/4")
    print("For 320 <= Jt <= 640 truncation norm < 1e-200, blank-side probability < 0.0003")

    def check(tag, ideal, threshold, margin, trials):
        # Round the margin down. Lower bound exp(x) with positive terms.
        yes = ideal*Q(9997, 10000)
        assert min(yes-threshold, threshold-Q(1, 2)) >= margin
        x = 2*trials*margin**2
        assert sum(x**k/factorial(k) for k in range(20)) > 200
        print(tag, "yes >=", lower(yes), "null <= 1/2", "threshold", threshold,
              "N", trials, "each error < 1/200")

    check("Ch20 input", (1+Q("0.0046333293"))/2, Q("0.50115"), Q("0.001"), 2700000)
    check("Local I,X,Z", (1-q)/2, Q(13, 24), Q("0.041"), 1600)


def reader(entries):
    v = np.array([complex(a, b) for a, b in entries])
    v /= np.linalg.norm(v)
    u = v.reshape(2, 3).conj()
    amp = np.linalg.norm(u, axis=0)
    u = u/amp
    eye = np.eye(18)
    beta = np.kron(np.eye(6), amp[:, None])
    W = np.zeros((18, 18), dtype=complex)
    for i in range(3):
        for j in range(3):
            W[3*i+j::9, 3*j+i::9] = np.outer(u[:, j], u[:, i].conj())
    O = pt(np.outer(v, v.conj()))
    close(W, W.conj().T)
    close(W@W@W, W)
    close(beta.conj().T@W@beta, O)
    # Polynomial values at W = -1, 0 and 1 avoid roundoff at sqrt(0).
    plus = (W@W+W)/2+(eye-W@W)/np.sqrt(2)
    minus = plus-W
    U = np.block([[plus, minus], [minus, -plus]])
    close(U@U, np.eye(36))
    close(U.conj().T, U)
    h = np.diag([i+j for _ in range(4) for i in ENERGIES for j in ENERGIES])
    close(U@h, h@U)
    F = (np.eye(6)-O)/2
    close(beta.conj().T@minus@minus@beta, F)
    return U, h, amp, F


def flight():
    """Independent finite-chain diagonalization with both noncommuting links."""
    U, h, amp, F = reader(LOCAL)
    A = np.array([np.eye(2), [[0, 1], [1, 0]], [[1, 0], [0, -1]]])
    # Order is position, bit, spectator, clock, battery, field.
    source = np.zeros((72, 72))
    for r in range(36):
        source[2*r:2*r+2, 2*r:2*r+2] = A[(r//3) % 3]
    meter = np.kron(U, np.eye(2))
    total = np.kron(h, np.eye(2))
    close(source@total, total@source)
    L, d = 8, 4
    H = np.kron(np.eye(L), total+2*np.eye(72)).astype(complex)
    for x in range(1, L):
        gate = {1: source, d: meter}.get(x, np.eye(72))
        here, prev = slice(72*x, 72*x+72), slice(72*x-72, 72*x)
        H[here, prev], H[prev, here] = -gate, -gate.conj().T
    psi = np.zeros((L, 2, 2, 3, 3, 2), dtype=complex)
    for r in range(2):
        psi[0, 0, r, :, :, r] = amp[None, :]/np.sqrt(6)
    psi = psi.ravel()
    close(np.vdot(psi, psi), 1)
    state = A.transpose(2, 0, 1).reshape(6, 2)/np.sqrt(6)
    rho = state@state.T
    close(np.trace(rho@F), 7/12)
    dephased = rho * np.tile(np.eye(3), (2, 2))
    close(np.trace(dephased@F), 5/12)
    # Evolve full source and chain without the gauge conjugation.
    E, P = np.linalg.eigh(H)
    e, p = np.linalg.eigh(2*np.eye(L)-np.eye(L, k=1)-np.eye(L, k=-1))
    assert E[0] > 0 and E[-1] < 28
    for t in (0.4, 2.6, 5.3, 10.0):
        free = p@(np.exp(-1j*e*t)*p[0, :])
        evolved = P@(np.exp(-1j*E*t)*(P.conj().T@psi))
        bit = abs(evolved.reshape(L, 2, -1)[:, 1, :])**2
        close(bit[:d].sum(), 0)
        close(bit.sum(), (7/12)*np.linalg.norm(free[d:])**2)
    print("8-site two-link Hamiltonian checked including reflection. Dephased ideal bit = 5/12")


def sine_ladder():
    """Direct construction of finite energy sectors, including boundary sectors."""
    n = 10
    amp = np.sin(np.pi*np.arange(1, n+1)/(n+1))*np.sqrt(2/(n+1))
    c = np.cos(np.pi/(n+1))
    close(amp[:-1]@amp[1:], c)
    offset = [(0, 0), (1, 0), (0, 1)]*2
    K = np.array([[c**sum(x != y for x, y in zip(a, b)) for b in offset]
                  for a in offset])
    _, _, _, F = reader(CH20)
    G = F/K
    ev = np.linalg.eigvalsh(G)
    assert ev[0] > 0 and ev[-1] < 1
    blocks = {}
    for i, (a, b) in enumerate(offset):
        for x in range(n):
            for y in range(n):
                blocks.setdefault((a+x, b+y), []).append((i, amp[x]*amp[y]))
    recovered = np.zeros_like(F)
    for sector in blocks.values():
        for i, u in sector:
            for j, v in sector:
                recovered[i, j] += u*v*G[i, j]
    close(recovered, F)
    print("Two finite sine ladders n=10 give the Ch20 effect in the general construction")


def long_path():
    L = 4096
    theta = np.pi*np.arange(1, L+1)/(L+1)
    left = 2/(L+1)*np.sin(np.arange(1, 5)[:, None]*theta)*np.sin(theta)
    for t in (320, 413, 510, 640):
        miss = np.linalg.norm(left@np.exp(2j*t*np.cos(theta)))**2
        assert miss < 0.0003
    print("Direct standing-wave sum checked at Jt = 320, 413, 510, 640")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use plain Python with assertions enabled.")
    exact()
    print("Floating-point diagnostics")
    reader(CH20)
    print("Ch20 three-level effect, conserved energy and unitary dilation checked")
    flight()
    sine_ladder()
    long_path()
