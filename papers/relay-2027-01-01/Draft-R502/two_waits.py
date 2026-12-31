"""R502 synthetic experiment. Run with Python 3, NumPy and SciPy.

Each table entry is a signed product of two sharp binary reads averaged over
one exponential wait. Rows other than the first include an independent wait
before the first read. All waits share one unknown rate. Exact means are
simulated here. Finite-shot uncertainties are outside this demonstration.
"""
import os

for variable in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[variable] = "1"

from functools import reduce
from itertools import product

import numpy as np
from scipy.linalg import solve


TOL = 1e-10
I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.]).astype(complex)
PAULI = dict(zip("IXYZ", (I, X, Y, Z)))


def close(x, y):
    np.testing.assert_allclose(x, y, atol=TOL, rtol=0)


def tensor(*matrices):
    return reduce(np.kron, matrices)


def word(name):
    return tensor(*(PAULI[c] for c in name))


def comm(a, b):
    return a @ b - b @ a


def probes(n, raw=True):
    # Three spins in total. When n=2 the third spin is a spectator.
    # Its Z sign encodes both handed sectors in the raw controls.
    names = ["".join(s) for s in product("IXYZ", repeat=n)
             if 1 <= sum(c != "I" for c in s) <= 2]
    words = np.stack([word(s + "I"*(3-n)) for s in names])
    suffix = ("Z" if raw else "I") * (3-n)
    signs = [word("I"*i + a + "I"*(n-i-1) + suffix)
             for i in range(n) for a in "XYZ"]
    return names, words, signs


def simulate(h, jumps, rate, rho):
    """Heisenberg resolvent, with matrices flattened in row-major order."""
    unit = np.eye(len(h))
    left = lambda a: np.kron(a, unit)
    right = lambda a: np.kron(unit, a.T)
    generator = 1j*(left(h) - right(h))
    for j in jumps:
        m = j.conj().T @ j
        generator += np.kron(j.conj().T, j.T) - (left(m) + right(m))/2
    eye = np.eye(len(generator))
    resolvent = solve(eye - generator/rate, eye)
    close(resolvent @ unit.ravel(), unit.ravel())
    omega = (resolvent.conj().T @ rho.ravel()).reshape(h.shape)
    close(omega, omega.conj().T)
    close(omega.trace(), 1)
    assert np.linalg.eigvalsh(omega).min() > 0
    assert np.linalg.norm(omega - rho) > 1e-3
    return resolvent, omega


def records(words, signs, rho, omega, resolvent):
    """Supply measured means and coefficient indices only to the fit."""
    tables = []
    for a in signs:
        f = 1j*comm(words, a)
        idx = np.flatnonzero(np.linalg.norm(f, axis=(1, 2)) > 1e-12)
        # First sign A, then the nonzero commutator signs i[P,A]/2.
        controls = np.concatenate((a[None], f[idx]/2))
        unit = np.eye(len(a))
        close(controls @ controls, np.broadcast_to(unit, controls.shape))
        plus, minus = (unit + controls)/2, (unit - controls)/2
        states = np.stack([rho] + [omega]*len(idx))
        signed = plus @ states @ plus - minus @ states @ minus
        waited = (controls.reshape(len(controls), -1) @ resolvent.T).reshape(controls.shape)
        table = np.einsum("aij,bji->ab", signed, waited)
        close(table.imag, 0)
        assert np.max(np.abs(table)) <= 1 + TOL
        tables.append((idx, table.real))
    return tables


def cost(row, trial):
    idx, table = row
    d = 2*trial[idx]
    return 2*(1 - np.r_[1, d] @ table @ np.r_[1, -d])


def fit(tables, count):
    """Minimize the summed cost from sign data, without the model or rate."""
    # Per row the score is 2(1 - [1,2d] table [1,-2d]^T).
    # Only the quadratic block may be symmetrized before the fit.
    linear = np.zeros(count)
    quadratic = np.zeros((count, count))
    for idx, table in tables:
        linear[idx] += 2*(table[0, 1:] - table[1:, 0])
        sub = table[1:, 1:]
        quadratic[np.ix_(idx, idx)] += 2*(sub + sub.T)
    assert np.linalg.eigvalsh(quadratic).min() > TOL
    return solve(2*quadratic, -linear, assume_a="pos")


def identity(trial, words, signs, tables, rho, omega, resolvent, h, jumps, rate):
    """Independent operator checks, never used to estimate the coefficients."""
    candidate = np.einsum("k,kij->ij", trial, words)
    totals = np.zeros(3)
    for a, row in zip(signs, tables):
        d = 1j*comm(candidate, a)
        z = (resolvent @ (a - d).ravel()).reshape(a.shape)
        close(z, z.conj().T)
        lz = 1j*comm(h, z)
        q = np.zeros_like(z)
        for j in jumps:
            adj = j.conj().T
            m = adj @ j
            lz += adj @ z @ j - (m @ z + z @ m)/2
            dz = comm(j, z)
            q += dz.conj().T @ dz
        close(z - lz/rate, a - d)
        error = (z - a) @ (z - a)
        parts = np.array([(rho @ error).trace(), (omega @ error).trace(),
                          (omega @ q).trace()/rate])
        close(parts.imag, 0)
        assert parts.real.min() >= -TOL
        close(parts.sum(), cost(row, trial))
        totals += parts.real
    return totals


def main():
    # A faithful product state. Every case checks that the pre-wait changes it.
    rho = tensor((I + .2*X - .1*Y + .3*Z)/2,
                 (I + .3*X + .2*Y - .1*Z)/2,
                 (I - .1*X + .3*Y + .2*Z)/2)
    assert np.linalg.eigvalsh(rho).min() > 0
    rate = 1.7
    dephase = [.4*word("IIZ")]
    relax = [np.sqrt(.37)*tensor((X + 1j*Y)/2, I, I)]
    # Schrödinger evolution under the relaxation jump is nonunital.
    assert np.linalg.norm(comm(relax[0], relax[0].conj().T)) > .1
    zero = np.zeros_like(rho)
    cases = [
        # Label, visible spins, raw controls, extra Hamiltonian, jumps, exact fit.
        ("Pair motion", 3, True, zero, [], True),
        ("Three-body term", 3, True, .52*word("XYZ"), [], False),
        ("Relaxation", 3, True, zero, relax, False),
        ("Commuting spectator", 2, True, .29*word("IIZ"), dephase, True),
        ("Hidden coupling", 2, True, .47*word("XIZ"), dephase, False),
        ("Hidden flip, raw", 2, True, .41*word("IIX"), dephase, False),
        ("Hidden flip, even", 2, False, .41*word("IIX"), dephase, True),
    ]
    print("Synthetic exact means. Each cost is summed over the observed signs.")
    print("The last three columns are the two squared errors and the jump term.")
    print(f"{'Model and controls':23s} {'Fit size':>8s} {'Cost':>11s} "
          f"{'Reset':>11s} {'Pre-wait':>11s} {'Jump':>11s}")
    checks = 0
    wrong_cost = None
    for label, n, raw, extra, jumps, exact in cases:
        names, words, signs = probes(n, raw)
        # Nonzero physical coefficients for every one- and two-site word.
        k = np.arange(len(names))
        truth = .017*(1 + (11*k + 2) % 13)*np.where((7*k) % 5 < 2, -1, 1)
        h = np.einsum("k,kij->ij", truth, words) + extra
        r, omega = simulate(h, jumps, rate, rho)
        tables = records(words, signs, rho, omega, r)
        best = fit(tables, len(names))
        minimum = sum(cost(row, best) for row in tables)
        for trial in (np.zeros_like(best), .13*np.cos(k), best):
            parts = identity(trial, words, signs, tables, rho, omega, r,
                             h, jumps, rate)
            assert minimum <= parts.sum() + TOL
            checks += len(signs)
        close(minimum, parts.sum())
        if exact:
            close(best, truth/rate)
            close(minimum, 0)
        else:
            assert minimum > .01
        if label == "Pair motion":
            # Deliberate protocol error. Reset instead of pre-waiting.
            wrong = records(words, signs, rho, rho, r)
            biased = fit(wrong, len(names))
            wrong_cost = sum(cost(row, biased) for row in wrong)
            assert wrong_cost < -.001
            assert np.linalg.norm(biased - truth/rate) > .001
        if label == "Relaxation":
            assert parts[2] > .01
            # A common change of physical clock units leaves the data unchanged.
            scale = 3.2
            r2, omega2 = simulate(scale*h, [np.sqrt(scale)*j for j in jumps],
                                  scale*rate, rho)
            scaled = records(words, signs, rho, omega2, r2)
            for (_, t), (_, t2) in zip(tables, scaled):
                close(t, t2)
            close(fit(scaled, len(names)), best)
        values = [0. if abs(x) < TOL else x for x in (minimum, *parts)]
        print(f"{label:23s} {len(names):8d} " + " ".join(f"{v:11.7f}" for v in values))
    print(f"{checks} per-sign cost identities passed at absolute tolerance {TOL:g}.")
    print("All exact fits recovered every visible coefficient divided by the wait rate.")
    print("All resets were faithful and nonstationary. A common clock rescaling")
    print("preserved the relaxation tables and the dimensionless fit.")
    print("The last two rows use the same dynamics. Even signs miss the hidden flip.")
    print(f"Skipping the pre-wait in the first row gave a spurious minimum of {wrong_cost:.7f}.")


if __name__ == "__main__":
    main()
