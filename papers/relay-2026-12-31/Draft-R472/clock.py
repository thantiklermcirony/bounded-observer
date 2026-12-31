"""R472. Exact folded moments and synthetic coherent tests of cyclic shifts.

Python 3.11, NumPy. Calls route a coherent branch through S, I or S^{-1}.
In the two-clock comparison, q calls are allowed on EACH clock. The clocks
start in separate localized states and share the same (unknown) flux.
The alternative draws independent uniform static phases, held per clock.
"""
from collections import defaultdict
from fractions import Fraction
from math import comb
import numpy as np


def close(a, b):
    np.testing.assert_allclose(a, b, atol=2e-11, rtol=2e-11)


def shift(n, phi):
    S = np.roll(np.eye(n, dtype=complex), 1, axis=0)
    S[0, -1] = np.exp(1j*phi)
    return S


def phases(n, phi):
    return (phi + 2*np.pi*np.arange(n))/n


def distance(a, b):
    close(a, a.conj().T)
    close(b, b.conj().T)
    close(np.trace(a), 1.)
    close(np.trace(b), 1.)
    return np.abs(np.linalg.eigvalsh(a-b)).sum()/2


def chebyshev(x, order):
    values = [Fraction(1), Fraction(x)]
    for _ in range(2, order+1):
        values.append(2*x*values[-1] - values[-2])
    return values[:order+1]


def raw_moments(n, cos_phi, order):
    """E[y^j] for y=(8h)^2=2-z-z^{-1}, by exact Laurent expansion."""
    T = chebyshev(cos_phi, order//n)
    return [comb(2*j, j) + 2*sum((-1)**(n*r)*comb(2*j, j-n*r)*T[r]
                                  for r in range(1, j//n+1))
            for j in range(order+1)]


def folded_moments(raw):
    """Recover E[T_j(1-y/2)] using only the moments, with exact fractions."""
    prev, cur = [], [Fraction(1)]
    result = []
    for j in range(len(raw)):
        result.append(sum(a*b for a, b in zip(cur, raw)))
        if j == 0:
            nxt = [Fraction(1), Fraction(-1, 2)]
        else:
            # T_{j+1}(1-y/2) = (2-y) T_j(1-y/2) - T_{j-1}(1-y/2)
            nxt = [2*x for x in cur] + [Fraction(0)]
            for i, x in enumerate(cur):
                nxt[i+1] -= x
            for i, x in enumerate(prev):
                nxt[i] -= x
        prev, cur = cur, nxt
    return result


def check_fold():
    order = 48
    cases = 0
    for n in range(1, 13):
        for u in (-1, Fraction(-2, 5), 0, Fraction(1, 3), 1):
            raw = raw_moments(n, u, order)
            folded = folded_moments(raw)
            predicted = chebyshev(u, order//n)
            for j in range(order+1):
                assert folded[j] == (0 if j % n else predicted[j//n])
            assert next(j for j in range(1, order+1) if folded[j]) == n*(2 if u == 0 else 1)
            # Independent Hermitian realization of the squared rest signal.
            phi = np.arccos(float(u))
            S = shift(n, phi)
            D = np.eye(n)-S
            O = np.zeros_like(S)
            h = np.block([[O, D], [D.conj().T, O]])/8
            close(h, h.conj().T)
            y = 64*h@h
            close(y[:n, :n], 2*np.eye(n)-S-S.conj().T)
            p = np.eye(2*n)
            for j in range(13):
                close(p[0, 0], float(raw[j])/4**j)
                p = p@(y/4)
            cases += 1
        # The reflected spectra really agree, including multiplicities
        # as probabilities after normalization by the two different sizes.
        assert raw_moments(n, 0, order) == raw_moments(2*n, -1, order)
        close(np.sort(np.repeat(np.cos(phases(n, np.pi/2)), 2)),
              np.sort(np.cos(phases(2*n, np.pi))))
    print(f"exact raw-to-Chebyshev checks through order {order}: {cases} spectra")
    print("Hermitian rest signal through order 12 passed")
    print("folded ambiguity N at cos(phi)=0 versus 2N at cos(phi)=-1: N=1..12")


def branch_density(S, powers, second=None):
    # After tracing the clock, entry (a,b) is <S^b 0|S^a 0>/m.
    paths = np.array([np.linalg.matrix_power(S, int(a))[:, 0] for a in powers])
    gram = paths@paths.conj().T
    if second is not None:
        mirror = np.array([np.linalg.matrix_power(second, -int(a))[:, 0]
                           for a in powers])
        gram *= mirror@mirror.conj().T
    return gram/len(powers)


def check_optimal():
    count = 0
    examples = []
    for n in range(1, 13):
        for q in range(13):
            m = 1 + (2*q)//n
            a = -q + n*np.arange(m)
            assert np.max(abs(a)) <= q
            target = 1-1/m
            assert (target > 0) == (q >= (n+1)//2)
            # The grid integral is exact here since orders are at most 2q.
            ensemble = np.exp(1j*np.outer(a, phases(2*q+1, 0.)))
            uniform = ensemble@ensemble.conj().T/(m*(2*q+1))
            close(uniform, np.eye(m)/m)
            average = np.zeros_like(uniform)
            for phi in phases(m, .47):
                S = shift(n, phi)
                rho = branch_density(S, a)
                pair = branch_density(S, a, S)
                close(distance(rho, uniform), target)
                close(distance(pair, uniform), target)
                # A known-flux reference for one clock, no such phase for two.
                ref = np.exp(1j*a*phi/n)/np.sqrt(m)
                close(rho, np.outer(ref, ref.conj()))
                close(pair, np.ones((m, m))/m)
                average += rho/m
            close(average, uniform)
            count += 1
            if n == 7 and q in (3, 4, 7, 11):
                examples.append((q, m, distance(rho, uniform), distance(pair, uniform)))
    print(f"sharp witness and first informative q=ceil(N/2): {count} (N,q) pairs")
    print("N=7   q per clock   branches   known flux   shared unknown flux")
    for q, m, one, two in examples:
        print(f"{q:16d}{m:11d}{one:13.6f}{two:22.6f}")
    print("uniform unknown flux erased the single-clock witness in every case")


def density(rows):
    # Each row stores a column vector in transposed form.
    return rows.T@rows.conj()


def control_test(rng, n, q, copies):
    """Check the residue bound on nonorthogonal paths and actual shifts."""
    d, phi = 5, .713
    first = np.eye(d, dtype=complex)[0]
    amps = {(0,)*copies: first}
    S = shift(n, phi)
    psi = np.zeros((d,) + (n,)*copies, complex)
    psi.flat[0] = 1.
    for _ in range(q):
        for slot in range(copies):
            mix = np.linalg.qr(rng.normal(size=(d, d))+1j*rng.normal(size=(d, d)))[0]
            routes = rng.permutation([-1, -1, 0, 1, 1])
            psi = np.tensordot(mix, psi, axes=1)
            for i, step in enumerate(routes):
                rotated = np.tensordot(np.linalg.matrix_power(S, int(step)),
                                       psi[i], axes=(1, slot))
                psi[i] = np.moveaxis(rotated, 0, slot)
            nxt = defaultdict(lambda: np.zeros(d, complex))
            for key, a in amps.items():
                for i, value in enumerate(mix@a):
                    k = list(key)
                    k[slot] += int(routes[i])
                    nxt[tuple(k)][i] += value
            amps = nxt

    indices = np.array(list(amps))
    vectors = np.array(list(amps.values()))
    uniform = density(vectors)
    direct = density(psi.reshape(d, -1).T)

    def reduced(flux):
        mu = phases(n, flux)
        angles = np.stack(np.meshgrid(*([mu]*copies), indexing="ij"), axis=-1)
        a = np.exp(1j*angles.reshape(-1, copies)@indices.T)@vectors
        return density(a)/len(a)

    close(direct, reduced(phi))
    # Flux integration enforces equal total exponents after residue matching.
    # For one clock it restores the continuum. For two it gives a minimax
    # upper bound since every robust test must work for the average as well.
    grid = phases(4*q+1, .37)
    average = sum(reduced(f) for f in grid)/len(grid)
    groups = defaultdict(lambda: np.zeros(d, complex))
    for key, a in amps.items():
        r = tuple(i % n for i in key)
        if copies == 1:
            groups[r] += np.exp(1j*sum(key)*phi/n)*a
        else:
            groups[r + (sum(key),)] += a
    cycle = density(np.array(list(groups.values())))
    close(cycle, direct if copies == 1 else average)
    if copies == 1:
        close(average, uniform)
    m = 1 + (2*q)//n
    assert np.linalg.eigvalsh(m*uniform-cycle).min() >= -2e-11
    assert distance(cycle, uniform) <= 1-1/m+2e-11


if __name__ == "__main__":
    check_fold()
    check_optimal()
    rng = np.random.default_rng(472)
    for n in range(1, 8):
        for q in range(7):
            for copies in (1, 2):
                control_test(rng, n, q, copies)
    print("98 mixed-path circuits matched static hidden sectors and residue bounds")
