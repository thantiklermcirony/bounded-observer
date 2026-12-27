"""R305. One unreversed occupation count, retained answer and coherent remainder.
Direct matrix calculations in double precision. See Delay.md for guarantees
conditional on the numerical inequalities. No input, random samples or SDP.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

from math import sqrt
import numpy as np


def sites(w):
    return [i for i in range(256) if i.bit_count() == w]


def beat(w):
    labels = sites(w)
    H = np.zeros((len(labels), len(labels)))
    K = np.zeros(len(labels))
    for i, x in enumerate(labels):
        for j, prime in enumerate((2, 3, 5, 7, 11, 13, 17, 19)):
            if x & (1 << j):
                H[i, i] += .8*(sqrt(prime) % 1)
                K[i] += 1.3*((x >> ((j+1) % 8)) & 1)
                for step in (-2, -1, 1, 2):
                    dest = 1 << ((j+step) % 8)
                    if not x & dest:
                        H[i, labels.index(x-(1 << j)+dest)] = (
                            1 if abs(step) == 1 else .6)
    vals, v = np.linalg.eigh(H)
    tick = (v*np.exp(-1j*vals))@v.T*np.exp(-1j*K)
    return np.linalg.matrix_power(tick, 8)


def effects(T):
    U = {w: beat(w) for w in range(1, 5)}
    cuts = {}
    for p in range(8):
        for w in range(1, 5):
            labels, small = sites(w), sites(w-1)
            mask = 1 << p
            z = [i for i, x in enumerate(labels) if not (x & mask)]
            f = [i for i, x in enumerate(labels) if x & mask]
            g = [small.index(labels[i]-mask) for i in f]
            cuts[p, w] = np.ix_(z, z), np.ix_(f, f), np.ix_(g, g), f
    E = np.zeros((T, 70, 70), complex)
    # Reuse one reverse sweep for all durations ending on the same port.
    for last in range(8):
        A = {0: np.zeros((1, 1), complex)}
        for w in range(1, 5):
            C = U[w][cuts[last, w][-1]]
            A[w] = C.conj().T@C
        for t in range(1, T+1):
            start = (last+1-t) % 8
            if start == 0:
                E[t-1] = A[4]
            for w in range(4, 0, -1):
                z, f, g, _ = cuts[(start-1) % 8, w]
                B = np.zeros_like(A[w])
                B[z] = A[w][z]
                B[f] = A[w-1][g]
                A[w] = U[w].conj().T@B@U[w]
    assert np.max(abs(E-E.conj().transpose(0, 2, 1))) < 1e-11
    return (E+E.conj().transpose(0, 2, 1))/2


def forward_check(E):
    # Independent small-tree check. Accumulate every orthogonal history
    # as an amplitude matrix, checking ALL 70 x 70 entries of each effect.
    U = [beat(w) for w in range(5)]
    labels = [sites(w) for w in range(5)]
    histories = [(4, np.eye(70))]
    for t in range(8):
        effect = np.zeros((70, 70), complex)
        updated = []
        for w, A in histories:
            B = U[w]@A
            for b in range(min(w, 1)+1):
                C = np.zeros((len(labels[w-b]), 70), complex)
                for i, x in enumerate(labels[w]):
                    if (x >> t) & 1 == b:
                        C[labels[w-b].index(x-(b << t))] = B[i]
                if b:
                    effect += C.conj().T@C
                updated.append((w-b, C))
        assert np.linalg.norm(effect-E[t]) < 1e-10
        histories = updated
    print("Forward history check agrees for packets 1 through 8.")


def scan(E):
    x = np.linalg.eigvalsh(E)
    assert x.min() > -1e-11 and x.max() < 1+1e-11
    x[x < 1e-12] = 0
    x[x > 1-1e-12] = 1
    lo, hi = x[:, 0], x[:, -1]
    f = (1+np.sqrt(lo*hi)+np.sqrt((1-lo)*(1-hi)))/2
    avg = np.sqrt(x).mean(1)**2+np.sqrt(1-x).mean(1)**2
    print("packet mean_click min_click max_click fixed_worst mixed_input")
    for t in list(range(1, 17))+[24, 32, 64, 128]:
        i = t-1
        print("%3d" % t, *("%.8g" % v for v in
                            (x[i].mean(), lo[i], hi[i], f[i], avg[i])))
    assert abs(f[1]-.51191331) < 1e-7
    assert .9174 < f[:8].max() < .9175
    assert f[8] > .923 and f[9] < .885
    assert np.linalg.norm(E.sum(0)-4*np.eye(70)) < 1e-5
    assert np.linalg.norm(E[0]@E[0]-E[0]) < 1e-10


def fair(E, rotate, steps):
    # All four branches have outer schedule weight 1/2.
    mats = []
    for t in (6, 7):
        vals, v = np.linalg.eigh(E[t-1])
        for a in (vals, 1-vals):
            assert a.min() > .006
            mats.append((v*np.sqrt(a))@v.conj().T)
    eye = np.eye(70)
    rho = eye/70
    lower, upper = 0., 1.
    for k in range(steps):
        H = np.zeros_like(rho, dtype=complex)
        cost = 0.
        for A in mats:
            if rotate:
                left, s, right = np.linalg.svd(A@rho)
                W = (left@right).conj().T
                assert np.linalg.norm(W.conj().T@W-eye) < 1e-10
                P = W@A
                a = s.sum()
                assert abs(np.trace(P@rho)-a) < 1e-10
            else:
                P = A
                a = np.trace(A@rho).real
            cost += a*a/2
            H += .5*a*(P+P.conj().T)
        d, v = np.linalg.eigh(H)
        lower = max(lower, d[0]-cost)
        upper = min(upper, cost)
        # The bounds come from that pass alone. No convergence assumption.
        m = v[:, :1]
        rho = (1-2/(k+3))*rho + (2/(k+3))*(m@m.conj().T)
    assert lower <= upper+1e-10
    return lower, upper


def main():
    E = effects(128)
    forward_check(E)
    scan(E)
    l, u = fair(E, False, 256)
    assert .8918 < l <= u < .8919
    print("fair 6/7 polar only, numerical bracket [0.8918, 0.8919]")
    l, u = fair(E, True, 480)
    assert .9215 < l <= u < .9226
    print("fair 6/7 optimized, numerical bracket [0.9215, 0.9226]")
    print("Numerical bounds only. Table rounded to nearest.")


if __name__ == "__main__":
    main()
