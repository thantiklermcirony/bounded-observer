"""R435 complementary launches. Direct density matrices, no sibling imports.
Run with Python 3.11.9 and NumPy. Synthetic checks only.
"""
import os
from functools import reduce
from math import log2
for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"
import numpy as np


I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])
TOL = 2e-10


def kron(*args):
    return reduce(np.kron, args)


def same(a, b):
    np.testing.assert_allclose(a, b, atol=TOL, rtol=TOL)


def adj(U):
    return U.conj().T


def deficit(rho):
    w = np.linalg.eigvalsh(rho)
    assert np.min(w) > -TOL
    same(w.sum(), 1.)
    v = w[w > 1e-12]
    return log2(len(w)) + v @ np.log2(v)


def probability(rho, U, event):
    p = np.trace(event @ U @ rho @ adj(U))
    assert abs(p.imag) < TOL and -TOL < p.real < 1+TOL
    return p.real


def instrument(D, P, rates):
    # Order is pointers, tested register with any spectator, sign.
    m, d = len(rates), len(D)
    E, W = np.eye(d), np.eye(2**m)
    same(P @ P, E)
    same(adj(P), P)
    same(np.trace(P), 0.)
    same(adj(D), D)
    parity = kron(*([X]*m))
    B = sum(g*kron(*([I]*j+[Z]+[I]*(m-j-1))) for j,g in enumerate(rates))
    even = (W+parity)/2
    correct_sign = (np.eye(2*d)+kron(P, Z))/2
    F = kron(even, correct_sign)
    odd = kron(W-even, E, I)
    G = kron(W, D, I)+kron(B, kron(P,I)-kron(E,Z))
    same(F @ F, F)
    same(odd @ F, np.zeros_like(F))
    same(np.trace(F), len(F)/4)
    return G, F, odd


def inspect(label, D, P, rates, matched=False):
    G, F, odd = instrument(D, P, rates)
    N, d = len(F), len(D)
    E = np.eye(N)
    forward = F/(N/4)
    same(deficit(forward), 2.)
    rejected = E-F-odd  # Even X parity but broken sign correlation.
    same(rejected @ rejected, rejected)
    w, V = np.linalg.eigh(G)
    waits = (0., .25, .93, 1.81, 3.12)
    unitaries = [(V*np.exp(-1j*t*w)) @ adj(V) for t in waits]
    leaked = np.array([probability(forward, U, E-F) for U in unitaries])
    parity = np.array([probability(forward, U, odd) for U in unitaries])
    extra = np.array([probability(forward, U, rejected) for U in unitaries])
    same(leaked, parity+extra)
    if matched:
        same(leaked, 0.)
    else:
        assert max(parity) > 1e-4 and max(extra) > 1e-4

    inverted = (E-F)/(3*N/4)
    for k in range(4):
        L = 2**k
        flag = np.zeros((L,L))
        flag[0,0] = 1.
        q = 1/(4*L)
        target = kron(F, flag)
        rank = N*L*q
        launch = (np.eye(N*L)-target)/(N*L-rank)
        same(deficit(launch), -log2(1-q))
        # Partial traces retain the actual system and the actual flags.
        flag_state = np.trace(launch.reshape(N,L,N,L), axis1=0, axis2=2)
        same(flag_state, (np.eye(L)-flag/4)/(L-.25))
        marginal = np.trace(launch.reshape(N//(2*d), d, 2*L, N//(2*d), d, 2*L),
                            axis1=0,axis2=3)
        marginal = np.trace(marginal, axis1=1,axis2=3)
        same(marginal, np.eye(d)/d)
        # Independent preparation from a uniform diagonal mixture followed by
        # exclusion of the joint event has exactly the required density.
        anti = np.eye(N*L)-target
        postselected = anti @ (np.eye(N*L)/(N*L)) @ anti
        same(np.trace(postselected), 1-q)
        same(postselected/(1-q), launch)

        reverse = []
        for j, U in enumerate(unitaries):
            whole = kron(U, np.eye(L))
            p = probability(launch, whole, target)
            p_forward = probability(target/rank, whole, anti)
            same(p_forward, leaked[j])
            same(p, q/(1-q)*leaked[j])
            assert p+TOL >= q/(1-q)*parity[j]
            reverse.append(p)
        if k:
            assert abs(flag_state[0,0]-1/L) > 1e-3
            # Mere padding leaves the original entropy cost unchanged.
            padded = kron(inverted, np.eye(L)/L)
            same(deficit(padded), log2(4/3))
            j = int(np.argmax(leaked))
            p_pad = probability(padded, kron(unitaries[j],np.eye(L)), target)
            same(p_pad, leaked[j]/(3*L))
            if not matched:
                assert abs(p_pad-reverse[j]) > 1e-7
            if matched:
                # A flipped flag breaks the idle-flag promise on a correct law.
                flip = kron(X, np.eye(L//2))
                same(probability(launch, kron(unitaries[j],flip), target), q/(1-q))
        if k == 0:
            same(launch, inverted)
            peak = max(reverse)
    print(f"{label:19s} {max(parity):.7f}    {max(leaked):.7f}    {peak:.7f}")


def general_unitaries():
    # The two-way trace identity does not depend on the spin decomposition.
    rng = np.random.default_rng(435)
    tests = 0
    for d in (3,5,8):
        for rank in range(1,d):
            for _ in range(5):
                def haar():
                    A = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
                    Q, R = np.linalg.qr(A)
                    return Q*(np.diag(R)/abs(np.diag(R)))
                U, basis = haar(), haar()[:, :rank]
                F = basis @ adj(basis)
                C = np.eye(d)-F
                p = probability(F/rank, U, C)
                r = probability(C/(d-rank), U, F)
                same(r, rank/(d-rank)*p)
                tests += 1
    print(tests, "additional complex unitary and projector checks passed.")


def main():
    assert __debug__, "Run without -O"
    print("Peaks over five waits. Reverse column uses zero added flags.")
    print("model               odd parity   leave F      reverse red")
    inspect("matched spectator", .7*kron(I,Y), kron(X,I), [1.,.25], True)
    inspect("single spin", .52*Y+.2*Z, X, [.83])
    inspect("coupled spectator", .63*kron(X,Z)+.3*kron(I,X), kron(Y,I), [1.,.25])
    inspect("zero rate block", .73*X-.14*Z, Y, [.5,.5])
    inspect("three pointers", .27*Z+.48*Y, X, [1.,.25,.125])
    print("Flag count     q       entropy deficit bits   leakage multiplier")
    for k in range(4):
        q = 1/2**(k+2)
        print(f"{k:6d}       {q:.5f}       {-log2(1-q):.8f}             {q/(1-q):.8f}")
    print("100 joint probability checks and all system marginals passed.")
    print("Correct complement preparation differs from independent mixed padding.")
    print("A flipped flag produces false red even with exact agreement.")
    general_unitaries()


if __name__ == "__main__":
    main()
