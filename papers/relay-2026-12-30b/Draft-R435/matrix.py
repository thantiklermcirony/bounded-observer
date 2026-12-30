"""R435. Full density-matrix checks of the pointer parity experiment.
Synthetic examples only. Run with Python 3.11.9, NumPy and assertions enabled.
No imports from earlier experiments are needed.
"""
import os
from functools import reduce
from itertools import product

for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"
import numpy as np


I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])
WAITS = (0., .13, .71, 1.23, 3.47)
TOL = 2e-10


def tensor(*xs):
    return reduce(np.kron, xs)


def check(a, b):
    np.testing.assert_allclose(a, b, rtol=TOL, atol=TOL)


def dag(x):
    return x.conj().T


def unitary(spec, t):
    e, V = spec
    return (V*np.exp(-1j*t*e)) @ dag(V)


def entropy_bits(rho):
    e = np.linalg.eigvalsh(rho)
    assert min(e) >= -TOL
    check(e.sum(), 1)
    p = e[e > 1e-12]
    return -(p @ np.log2(p))


def event(F, rho):
    val = np.trace(F @ rho)
    assert abs(val.imag) < TOL and -TOL <= val.real <= 1+TOL
    return val.real


def x_products(m):
    # A list of all pure product preparations with even minus count.
    signs = [s for s in product((1, -1), repeat=m) if np.prod(s) == 1]
    return [tensor(*[(I+j*X)/2 for j in s]) for s in signs]


def one_detector(D, P, g, t):
    """R434 detector block with A=D and J=P, references omitted.
    Direct sign-sector evolution compared with an independent echo.
    Signed and zero rates are allowed. Zero supplies no information.
    """
    d = len(P)
    E = np.eye(d)
    p = 0.
    for s in (1, -1):
        sector = (E+s*P)/2
        rho = tensor(sector/d, (I+X)/2)
        M = tensor(D, I)+g*tensor(P-s*E, Z)
        U = unitary(np.linalg.eigh(M), t)
        p += event(tensor(E, (I-X)/2), U @ rho @ dag(U))
    V = unitary(np.linalg.eigh(D-g*P), -t) @ unitary(np.linalg.eigh(D+g*P), t)
    target = np.cos(2*g*t)*E-1j*np.sin(2*g*t)*P
    check(p, np.linalg.norm(V-target)**2/(4*d))
    if g == 0:
        check(p, 0.)
    return p


def experiment(label, H, K, P, b, matched=False):
    m = len(b)
    d, L = len(H), 2**m
    E, F = np.eye(d), np.eye(L)
    D = H-K
    check(dag(D), D)
    check(dag(P), P)
    check(P @ P, E)
    check(np.trace(P), 0.)
    # Tensor order is data (including hidden), sign, pointers.
    ec = np.eye(2*d)
    C = tensor(P, I)-tensor(E, Z)
    rho_c = (ec+tensor(P, Z))/(2*d)
    check(np.trace(rho_c.reshape(d, 2, d, 2), axis1=1, axis2=3), E/d)
    check(np.trace(rho_c.reshape(d, 2, d, 2), axis1=0, axis2=2), I/2)
    check(C @ rho_c, np.zeros_like(rho_c))
    parity = tensor(*([X]*m))
    rho_p = (F+parity)/L
    even = x_products(m)
    check(sum(even)/len(even), rho_p)
    rho = tensor(rho_c, rho_p)
    check(entropy_bits(rho), np.log2(len(rho))-2)
    # Replacing the mixed pointer by one fixed even X product costs m+1 bits.
    check(entropy_bits(tensor(rho_c, even[0])), np.log2(len(rho))-(m+1))
    B = sum(b[j]*tensor(*[Z if i == j else I for i in range(m)]) for j in range(m))
    G = tensor(D, I, F)+tensor(C, B)
    read = tensor(ec, (F-parity)/2)
    spec = np.linalg.eigh(G)
    # Representatives have first pointer bit zero. Retain multiplicities.
    signs = list(product((1, -1), repeat=m))
    rates = np.array([np.dot(b,z) for z in signs])
    check(B, np.diag(rates))
    reps = rates[:L//2]
    distinct = np.unique(abs(rates))
    selectors = []
    for j, g in enumerate(reps):
        # Verify Hamiltonian, sector mass, readout and launch in every pair.
        cols = np.eye(L)[:, [j, L-1-j]]
        R = tensor(ec, cols)
        check(dag(R) @ G @ R, tensor(D, I, I)+g*tensor(C, Z))
        check(G @ R, R @ (dag(R) @ G @ R))
        check(dag(R) @ rho @ R, (2/L)*tensor(rho_c, (I+X)/2))
        check(dag(R) @ read @ R, tensor(ec, (I-X)/2))
        selectors.append(R)
    probabilities = []
    wrong_weights = []
    wrong_launch = []
    for t in WAITS:
        U = unitary(spec, t)
        out = U @ rho @ dag(U)
        p = event(read, out)
        probabilities.append(p)
        # Explicitly test each pure even X product, including coherences
        # between different complement sectors. The recorded parity is inert
        # to these coherences. Full state equality is not required.
        effect = dag(U) @ read @ U
        for pure in even:
            check(event(effect, tensor(rho_c, pure)), p)
        # Wrong control. The sign has the right marginal but no correlation.
        independent = event(effect, tensor(ec/(2*d), rho_p))
        if matched:
            check(independent, .5*np.mean(np.sin(2*t*rates)**2))
            wrong_launch.append(independent)
        values = np.array([one_detector(D, P, g, t) for g in rates])
        check(values, values[::-1])
        check(p, np.mean(values))
        check(p, np.mean(values[:L//2]))
        for j, R in enumerate(selectors):
            pair_out = dag(R) @ out @ R
            check(event(tensor(ec, (I-X)/2), pair_out), (2/L)*values[j])
        unweighted = np.mean([values[np.flatnonzero(abs(rates)==g)[0]] for g in distinct])
        wrong_weights.append(abs(unweighted-p))
    peak = max(probabilities)
    if matched:
        check(peak, 0.)
        assert max(wrong_launch) > .1
    else:
        assert peak > 1e-6
    print(f"{label:21s} {d:2d} {m:2d}  {L//2:3d}     {len(distinct):3d}      {peak:.7f}")
    return len(even), max(wrong_weights), max(wrong_launch, default=0.)


def main():
    assert __debug__, "Run without -O"
    print("Full matrices. Peak red over five specified inspections.")
    print("case                   d  m  pairs  abs rates    peak red")
    K1 = .3*X+.49*Z
    K2 = tensor(Z,Z)+.3*tensor(X,I)+tensor(I,Y)
    K = tensor(K2,I)
    base = K+.43*tensor(I,I,Y)
    complex_link = base+.7*tensor(X,Z,Y)-.52*tensor(Y,X,Z)
    linked = tensor(K1,I)+.11*tensor(I,Y)+.71*tensor(Z,X)
    cases = [
        ("one pointer", K1+.3*X, K1, Y, [1.25], False),
        ("matched hidden", base, K, tensor(Y,I,I), [1.5,.25,.125], True),
        ("repeated and zero", K1+.8*Z, K1, X, [.5,.5,.5,.5], False),
        ("one hidden link", linked, tensor(K1,I), tensor(X,I), [1.5,.25,.125,.0625], False),
        ("two spins plus hidden", complex_link, K, tensor(I,Y,I), [1.5,.25,.125,.0625], False),
        ("other singleton", complex_link, K, tensor(X,I,I), [.125,.25,.5], False),
    ]
    results = [experiment(*case) for case in cases]
    assert results[2][1] > .001
    print("Mixed-launch entropy deficit 2 bits. Fixed even product deficit m+1 bits.")
    print(sum(x[0] for x in results)*len(WAITS), "pure even X-product event checks passed.")
    print("Maximum spurious red with independent sign in matched case",
          f"{results[1][2]:.7f}")
    print("Maximum error from equal weighting of distinct absolute rates in repeated case",
          f"{results[2][1]:.7f}")
    # Using D=H-K differs from the partial correction A_P in R434 Local.
    D, P = .8*Z, X
    parallel = (K1+P @ K1 @ P)/2
    gap = abs(one_detector(D, P, .8, 1.23)-one_detector(D+parallel, P, .8, 1.23))
    assert gap > .001
    print("Red difference if the commuting part of K is left in place", f"{gap:.7f}")
    print("All density, complement block, signed-rate mixture and echo checks passed.")


if __name__ == "__main__":
    main()
