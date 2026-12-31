"""Finite checks for R455. Unit duration, hbar=1, no experimental data.

Python 3.11 with NumPy and SciPy. Run with python -B passive.py.
"""
import os
for var in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[var] = "1"

from itertools import permutations
import numpy as np
from scipy.linalg import expm


def close(a, b, tol=2e-9):
    np.testing.assert_allclose(a, b, rtol=0, atol=tol)


def adj(a):
    return a.conj().T


def mean(h, rho):
    value = np.trace(h @ rho)
    close(value.imag, 0.)
    return value.real


def exchange(W, z, bath, initial, v):
    """Return port and source energy changes, interaction width and ergotropy."""
    d, m = len(z), len(bath)
    port = W*np.kron(z, np.eye(m))
    free = np.kron(np.eye(d), bath)
    rho = np.kron(np.eye(d)/d, initial)
    energies, basis = np.linalg.eigh(port + free + v)
    u = (basis*np.exp(-1j*energies)) @ adj(basis)
    final = u @ rho @ adj(u)
    close(np.trace(final), 1.)
    gain, cost, dv = (mean(h, final-rho) for h in (port, free, v))
    close(gain+cost+dv, 0.)
    width = np.ptp(np.linalg.eigvalsh(v))
    # Sorting the eigenvalues of the initial bath state in descending order
    # gives the least possible bath energy. The uniform port repeats each
    # energy d times and each probability d times with weight divided by d.
    floor = np.linalg.eigvalsh(bath) @ np.linalg.eigvalsh(initial)[::-1]
    resource = mean(bath, initial)-floor
    assert cost >= -resource-2e-9
    full = free+v
    joint = mean(full, rho)-np.linalg.eigvalsh(full) @ np.linalg.eigvalsh(rho)[::-1]
    initial_credit = mean(v, rho)-np.linalg.eigvalsh(v)[0]
    assert gain <= joint+2e-9
    assert joint <= resource+initial_credit+2e-9
    assert initial_credit <= width+2e-9
    assert gain <= resource+width+2e-9
    assert width <= 2*np.linalg.norm(v, 2)+2e-9
    reduced = np.trace(final.reshape(d, m, d, m), axis1=1, axis2=3)
    close(gain, W*mean(z, reduced-np.eye(d)/d))
    return gain, cost, width, resource, reduced


def matrices():
    rng = np.random.default_rng(455)

    def herm(n):
        a = rng.standard_normal((n, n))+1j*rng.standard_normal((n, n))
        return (a+adj(a))/2

    total = 0
    for d, m in [(2, 3), (3, 4), (4, 5)]:
        for _ in range(8):
            z = herm(d)
            z /= np.ptp(np.linalg.eigvalsh(z))
            e, b = np.linalg.eigh(herm(m))
            e = (e-e.min())/np.ptp(e)
            p = np.sort(rng.random(m))[::-1]
            p /= p.sum()
            v = herm(d*m)
            v *= rng.uniform(.1, 2.)/np.linalg.norm(v, 2)
            for W in [1., 8., 32., 128.]:
                bath = (b*(W*e)) @ adj(b)
                for passive, r in [(True, p), (False, p[::-1])]:
                    state = (b*r) @ adj(b)
                    gain, cost, width, resource, _ = exchange(W, z, bath, state, v)
                    if passive:
                        close(resource, 0.)
                        assert cost >= -2e-9 and gain <= width+2e-9
                    else:
                        assert resource > 0.
                    total += 1
    print(f"{total} finite energy checks passed. Uniform port, passive and inverted sources.")


def resonant():
    # Both gaps are W. A pi/2 pulse area follows from one fixed interaction
    # for unit time. No switch or intermediate operation is applied.
    z = np.diag([-.5, .5])
    v = np.zeros((4, 4))
    v[1, 2] = v[2, 1] = np.pi/2
    print("Equal gaps W. Initial port I/2. Interaction width pi.")
    print(" W    source    final P(upper)   port gain   bath gain   initial ergotropy")
    for W in (4., 32., 256.):
        for excited, name in enumerate(["ground", "excited"]):
            state = np.diag([1-excited, excited])
            a, b, width, work, final = exchange(W, z, W*z, state, v)
            close(final, state)
            close([a, b, width, work], [(excited-.5)*W, (.5-excited)*W, np.pi, excited*W])
            if excited and W > 2*np.pi:
                assert a > width
            print(f"{W:3.0f}   {name:7s}       {final[1,1].real:.6f}     {a:9.3f}"
                  f"   {b:9.3f}      {work:9.3f}")


def secular():
    # The drift and jumps are specified before choosing the detuning basis.
    H = np.array([[.2, .37+.14j, -.13j], [.37-.14j, -.11, .42+.08j],
                  [.13j, .42-.08j, .02]])
    jumps = [np.array([[0., .9, .1j], [0., 0., .8], [.2, .3j, 0.]]),
             np.array([[.1, 0., .2j], [.2j, 0., .15], [0., .27, 0.]])]
    eye = np.eye(3)
    drift = sum(F @ adj(F)-adj(F) @ F for F in jumps)
    eigen, U = np.linalg.eigh(drift)
    assert np.diff(eigen).min() > 1e-3
    assert np.linalg.norm(H @ drift-drift @ H) > .1
    H = adj(U) @ H @ U
    jumps = [adj(U) @ F @ U for F in jumps]
    pop = np.arange(0, 9, 4)
    flat = lambda a: a.reshape(-1, order="F")

    def law(rho):
        out = -1j*(H @ rho-rho @ H)
        for F in jumps:
            S = adj(F) @ F
            out += F @ rho @ adj(F)-(S @ rho+rho @ S)/2
        return out

    # Direct generator on matrix units, independently checked on populations.
    L = np.column_stack([flat(law(v.reshape(3, 3, order="F"))) for v in np.eye(9)])
    close(L @ flat(eye), flat(np.diag(eigen)))
    G = L[np.ix_(pop, pop)].real
    rates = sum(abs(F)**2 for F in jumps)
    close(G, rates-np.diag(rates.sum(axis=0)))
    close(G.sum(axis=0), 0.)
    uniform = np.ones(3)/3
    limit = expm(G) @ uniform
    assert np.linalg.norm(limit-uniform, 1) > .05
    close(limit.sum(), 1.)
    fmt = lambda p: " ".join(f"{v:.6f}" for v in p)
    print("Three levels. Fixed basis in increasing eigenvalue order of L(I).")
    print("Eigenvalues", fmt(eigen))
    print("exp(G) uniform", fmt(limit))
    # G stays fixed. Permute only the energies assigned to these basis rays.
    settings = list(permutations([-.5, -.15, .5]))
    detunings = np.array(settings)
    gains = detunings @ (limit-uniform)
    assert gains.min() < 0 < gains.max()
    print(f"Six orderings. Limiting change of mean Z from {min(gains):.6f} to {max(gains):.6f}.")
    print("    W     populations for maximal limiting gain     worst L1     worst trace distance")
    errors = []
    for W in [10., 100., 1000., 10000.]:
        states = []
        for values in settings:
            z = np.diag(values)
            C = -1j*(np.kron(eye, z)-np.kron(z.T, eye))
            rho = (expm(L+W*C) @ flat(eye/3)).reshape(3, 3, order="F")
            close(np.trace(rho), 1.)
            close(rho, adj(rho))
            assert np.linalg.eigvalsh(rho).min() >= -1e-10
            states.append(rho)
        p = np.array([a.diagonal().real for a in states])
        l1 = abs(p-limit).sum(axis=1).max()
        trace = max(abs(np.linalg.eigvalsh(a-np.diag(limit))).sum()/2 for a in states)
        assert np.max(abs((detunings*(p-uniform)).sum(axis=1)-gains)) <= trace+1e-9
        errors.append(trace)
        print(f"{W:5.0f}        {fmt(p[gains.argmax()])}           {l1:.7f}        {trace:.7f}")
    assert errors[-1] < min(.001, errors[0]/100)
    print("Synthetic examples. Finite samples do not prove the asymptotic limit.")


if __name__ == "__main__":
    matrices()
    resonant()
    secular()
