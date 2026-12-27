"""R273. Passive dark-port test for two different hidden swaps.

Use the full occupation-basis propagation of passive.py. No final filter.
All readout changes below are two-mode passive rotations and number counts.
"""

import os
if __name__ == "__main__":
    for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"):
        os.environ[name] = "1"

from itertools import combinations
from math import sqrt
import numpy as np

from passive import adj, annihilator, check, launch, lift, mixer


def swaps():
    ordinary = np.eye(4)[[0, 2, 1, 3]]
    fermionic = lift(np.array([[0., 1.], [1., 0.]]))
    check(fermionic, ordinary @ np.diag([1., 1., 1., -1.]))
    for u in (ordinary, fermionic):
        check(u @ u, np.eye(4))
    return ordinary, fermionic


def moved(D, s, j):
    """Compute the bit pattern and sign of e_j^dagger d_s |D> directly."""
    take, put = 1 << (2*s), 1 << (2*j+1)
    assert D & take and not (D & put)
    n = (D & (take-1)).bit_count()
    D ^= take
    n += (D & (put-1)).bit_count()
    return D | put, (-1)**n


def dark(columns, T, s=0):
    """If s=1 require both modes of bin 0 empty. All other spectators stay d."""
    j, i = s+1, s+2
    assert i < T
    bins = 1 << (2*T)
    D = sum(1 << (2*r) for r in range(s, T))
    first, left_sign = moved(D, s, j)
    last, right_sign = moved(D, i, j)
    assert (left_sign, right_sign) == (-1, 1)
    # Thus W = (-u_sj + u_ij)/sqrt(2) is the *sum* of the two raw strings.
    # Output "last" retains d_s. The intervening d_j and e_j are both full.
    read = columns.copy()
    mixer(read, 2*s, 2*i, sqrt(0.5), sqrt(0.5))
    chosen = read[last::bins]
    expected = (-left_sign*columns[first::bins]+right_sign*columns[last::bins])/sqrt(2)
    check(chosen, expected)
    return chosen


def tracial_returns(columns, U, T, c):
    """Direct two-point functions and their passive number-difference readings."""
    a = annihilator(2, 0)
    operators = [np.linalg.matrix_power(U, t) for t in range(T)]
    ops = [adj(w) @ a @ w for w in operators]
    D = sum(1 << (2*i) for i in range(T))
    bins = 1 << (2*T)
    alpha = (1+c)/2
    scale = 2*(1-alpha)*alpha**(T-1)  # continuous extension of alpha**T * eta
    check(columns[D::bins], alpha**T*np.linalg.matrix_power(U, T))

    def signed(s, t):
        changed, _ = moved(D, s, t)
        read = columns.copy()
        mixer(read, 2*s, 2*t+1, sqrt(0.5), sqrt(0.5))
        p = np.sum(abs(read[D::bins])**2)/4
        q = np.sum(abs(read[changed::bins])**2)/4
        return p-q

    for s, t in combinations(range(T), 2):
        target = float((t-s) % 2 == 0)
        direct = ops[t] @ adj(ops[s])
        check(np.trace(direct)/4, target/2)
        check(direct[0, 0], target)
        # Cross-multiply, since a completely open or closed arm can have
        # zero normalization. The actual return ratio needs a nonzero factor.
        check(signed(t, s)-signed(s, t), 2*alpha**T*scale*target)
    return ops[1] @ adj(ops[0])+adj(ops[0]) @ ops[1]


def trial(U, ordinary, T, c):
    columns = launch(U, c, T)
    A = tracial_returns(columns, U, T, c)
    expected = np.zeros((4, 4))
    if ordinary:
        expected[1, 2] = 2
    check(A, expected)
    alpha = (1+c)/2
    scale = 2*(1-alpha)*alpha**(T-1)
    W = dark(columns, T)
    # The common final free evolution disappears in the interaction frame.
    check(adj(np.linalg.matrix_power(U, T)) @ W, scale*A/sqrt(2))
    mixed = np.sum(abs(W)**2)/4
    vacuum = np.sum(abs(W[:, 0])**2)
    check(mixed, scale**2/2 if ordinary else 0.)
    check(vacuum, 0.)
    extra = None
    if T == 4:
        # Vacuum remedy. Require bin 0 empty in the *final* pattern. Its
        # particle entered the endpoint and the first swap put it in mode 1.
        # The remaining three bins interrogate that one-particle state.
        prefilled = dark(columns, T, s=1)[:, 0]
        transfer = sqrt((1-c*c)/2)
        suffix = 2*(1-alpha)*alpha**2
        check(prefilled, transfer*suffix*(np.linalg.matrix_power(U, 3) @ A[:, 2])/sqrt(2))
        extra = np.sum(abs(prefilled)**2)
        check(extra, (1-c*c)*suffix**2 if ordinary else 0.)
    return mixed, vacuum, extra


def main():
    ordinary, fermionic = swaps()
    taps = (-1., -0.5, 0., 0.25, 1/3, 0.35, 0.5, 0.6, 0.8, 0.95, 1.)
    print("Both swaps give normalized tracial anticommutator 0 at odd lag, 1 at even lag.")
    print("All entries are unconditional probabilities per launch, no filter.")
    print("          ordinary mixed       fermionic mixed    vacuum W   vacuum prefill W")
    print("     c       T=3       T=4       T=3       T=4       both   ordinary fermionic")
    for c in taps:
        a = trial(ordinary, True, 3, c)
        b = trial(ordinary, True, 4, c)
        f = trial(fermionic, False, 3, c)
        g = trial(fermionic, False, 4, c)
        values = [a[0], b[0], f[0], g[0], max(x[1] for x in (a, b, f, g)), b[2], g[2]]
        print(f"{c:6.3f}" + "".join(f"{p:10.7f}" for p in values))
    print("PASS 44 full Fock flights, every off-diagonal two-point pair and dark amplitude.")
    print("At c=+/-1 only the cross-multiplied identities apply.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
