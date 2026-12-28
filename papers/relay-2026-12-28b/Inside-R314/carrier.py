"""R314. One record, four spin states, three switches and one clock flag.
Finite model checks using NumPy only. The two rules use identical dials.
"""
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

T = np.array([[1/2, 2/3, 3/4], [1/2, 1/2, 1/2], [1/4, 1/3, 3/4]])
N = np.array([7/8, 3/4, 1/2])
D = len(N)
TAU = T.prod(axis=1)


def check(a, b, tol=2e-11):
    np.testing.assert_allclose(a, b, rtol=0, atol=tol)


def tensor(*args):
    out = args[0]
    for b in args[1:]:
        out = np.kron(out, b)
    return out


def rot(p):
    c, s = np.sqrt(1-p), np.sqrt(p)
    return np.array([[c, -s], [s, c]])


def proj(x):
    return np.outer(x, x.conj())


def fmt(a):
    return " ".join(f"{x:.8f}" for x in a)


def signals():
    # Flag order is clock, 1, 2, 3. The spin is last.
    X = np.array([[0., 1], [1, 0]])
    Y = np.array([[0., -1j], [1j, 0]])
    Z = np.diag([1., -1])
    A = [tensor(Z, p) for p in (X, Y, Z)]
    G = tensor(X, np.eye(2))
    bits = np.array([list(map(int, f"{i:04b}")) for i in range(16)])
    F = [np.diag(bits[:, 0]*(bits[:, j] if j else 1)) for j in range(4)]
    generators = [tensor(f, a) for f, a in zip(F, [G]+A)]
    coeff = np.array([.61, -.43, .37, .29])
    for site, (n, t) in enumerate(zip(N, T)):
        b = tensor(*(rot(p)[:, 0] for p in [n, *t]))
        J = tensor(b[:, None], np.eye(4))
        R = 2*J@J.T-np.eye(64)
        for k, (a, c) in enumerate(zip([G]+A, [n, *(n*t)])):
            check(J.T@generators[k]@J, c*a)
        h = sum(c*f for c, f in zip(coeff, generators))
        eff = J.T@h@J
        check((h+R@h@R)@J, 2*J@eff)
        check(eff@eff, (n*n*(coeff[0]**2+np.sum((t*coeff[1:])**2)))*np.eye(4))
        # Explicit reversible flight and its two-step first-order estimate.
        eps = .001
        u = R.copy()
        for c, f in zip(eps*coeff, generators):
            u = u@(np.eye(64)+(np.cos(c)-1)*(f@f)-1j*np.sin(c)*f)
        check(u.conj().T@u, np.eye(64))
        residue = np.linalg.norm(u@u@J-J@(np.eye(4)-2j*eps*eff), ord=2)
        assert residue < 2*(eps*np.sum(np.abs(coeff)))**2
        print("Site", site+1, "clock and velocities", fmt([n, *(n*t)]),
              "two-step residual below 0.000006")


def exchange(crossed):
    # Basis order is site, clock flag, three spatial flags.
    SZ = 16*D
    I = np.eye(SZ)
    clean = I[:, ::16]
    K = I-clean@clean.T
    clock = np.zeros_like(K)
    e = np.eye(D)
    packets = [tensor(*(rot(p) for p in t)) for t in T]
    for j, n in enumerate(N):
        clock += tensor(proj(e[j]), proj(rot(n)[1]), np.eye(8))
    for i, j in [(0, 1), (1, 2)]:
        C = I.copy()
        for a, b in [(i, j), (j, i)]:
            C += tensor(proj(e[a]), np.eye(2),
                        packets[b if crossed else a] - np.eye(8))
        minus = tensor(proj((e[i]-e[j])/np.sqrt(2)), np.eye(2), proj(np.eye(8)[7]))
        E = C.T@minus@C
        U = I-2*E
        check(U.T@U, I)
        for a, b in [(i, j), (j, i)]:
            arrive = (U@clean[:, a]).reshape(D, 16)[b]
            check(arrive@arrive, TAU[b if crossed else a])
        K += E
    vals, vecs = np.linalg.eigh(K)
    check(vals[0], 0.)
    gap = vals[1]
    assert gap > .01
    w = TAU.copy() if crossed else 1/TAU
    w /= w.sum()
    dark = clean@np.sqrt(w)
    check(proj(vecs[:, 0]), proj(dark))
    mu = w@N
    check(dark@clock@dark, mu)
    eps = .0001
    split = []
    for sign in (+1, -1):
        val = np.linalg.eigvalsh(K+sign*eps*clock)[0]
        bound = eps**2*mu*(1-mu)/(gap-2*eps)
        assert -1e-12 <= sign*eps*mu-val <= bound+1e-12
        split.append(val)
    # Coordinate density can be reassigned while keeping physical probabilities.
    density = 1/TAU
    components = np.sqrt(w/density)
    check(density*components**2, w)
    check(np.sum(N*density*components**2), mu)
    label = "Arrival" if crossed else "Departure"
    print(label, "weights", fmt(w), "clock", fmt([mu]))
    print(label, "gap and small-probe splitting / twice probe",
          fmt([gap, (split[0]-split[1])/(2*eps)]))


if __name__ == "__main__":
    signals()
    print("All-open transfer probabilities", fmt(TAU))
    exchange(True)
    exchange(False)
    print("All finite model checks passed.")
