"""R396. Three fixed-time tests of a cancelled generator. Python 3 and NumPy.
Synthetic systems only. Every invisible qubit starts tracial.
"""
from functools import reduce
from math import cos, pi, sin, sqrt
import numpy as np

I = np.eye(2, dtype=complex)
X, Y, Z = I[::-1], np.array([[0, -1j], [1j, 0]]), np.diag([1., -1.])
P = [I, X, Y, Z]
TOL = 5e-12


def word(labels):
    return reduce(np.kron, [P[j] for j in labels])


def unitary(h):
    e, v = np.linalg.eigh(h)
    return (v*np.exp(-1j*e)) @ v.conj().T


def wrong(u, y, expected):
    """Remove the known preparation contrast r from the binary wrong-sign rate."""
    d = len(u)
    m = np.trace(y @ u @ y @ u.conj().T).real / d
    assert abs(m) <= 1+TOL
    e = (1 - expected*m)/2
    r = .37
    rho = (np.eye(d) + r*y)/d
    miss = (np.eye(d) - expected*y)/2
    observed = np.trace(miss @ u @ rho @ u.conj().T).real
    assert abs(observed - ((1-r)/2 + r*e)) < TOL
    return max(e, 0.)


def inspect(drift, t, visible, quadrature=False):
    """First visible qubits are probed. Every score uses just one Y readout."""
    d = len(drift)
    n = d.bit_length()-1
    assert 1 <= visible <= n
    freq, v = np.linalg.eigh(drift)
    gaps = freq[:, None] - freq[None, :]
    loss = 1 - np.sinc(t*gaps/(2*pi))**2
    u0 = unitary(t*drift)
    records = []
    for i in range(visible):
        def site(label):
            return word([0]*i + [label] + [0]*(n-1-i))
        y = site(2)
        e0 = wrong(u0, y, 1)
        for axis in (1, 3):
            a = site(axis)
            ua = unitary(t*drift + pi*a/2)
            ea = wrong(ua, y, -1)
            overlap = np.trace(u0.conj().T @ ua).real/d
            weight = abs(v.conj().T @ a @ v)**2 / d
            variance = np.sum(weight*loss)
            m2 = np.sum(weight*gaps**2)
            m4 = np.sum(weight*gaps**4)
            assert abs(weight.sum()-1) < TOL
            assert pi*variance/12 <= overlap + TOL
            assert overlap <= sqrt(e0)+sqrt(ea)+TOL
            assert variance <= 12/pi*(sqrt(e0)+sqrt(ea))+TOL
            if quadrature:
                nodes, weights = np.polynomial.legendre.leggauss(32)
                avg = np.zeros_like(a, dtype=complex)
                for s, w in zip(nodes, weights):
                    u = unitary((s+1)*t*drift/2)
                    avg += w*(u.conj().T @ a @ u)/2
                assert abs(variance - (1 - np.linalg.norm(avg)**2/d)) < TOL
            records.append((i, axis, e0, ea, variance, overlap, m2, m4))
    return records


def examples():
    # T = 1. The final case has both driven rotation lengths exactly 3*pi/2.
    c = pi*(sqrt(17)-1)/4
    cases = [
        ("hidden only", np.kron(I, .4*X-1.3*Z)),
        ("visible-hidden XX", .46*np.kron(X, X)),
        ("alias 2pi ZZ", 2*pi*np.kron(Z, Z)),
        ("alias pi X", pi*X),
        ("alias pi Z", pi*Z),
        ("c(X+Z)", c*(X+Z)),
    ]
    print("One visible qubit, T = 1. Pure-equivalent wrong-sign scores")
    print("drift                 e0         eX         eZ         VX         VZ")
    rows = []
    for label, drift in cases:
        rx, rz = inspect(drift, 1., 1, quadrature=True)
        row = np.array([rx[2], rx[3], rz[3], rx[4], rz[4]])
        rows.append(row)
        print("%-18s" % label + " ".join("%10.7f" % abs(x) for x in row))
    assert np.max(abs(rows[0])) < TOL
    assert abs(rows[1][0]-sin(.46)**2) < TOL
    assert np.max(abs(rows[2]-[0, cos(pi*sqrt(17)/2)**2, 0, 1, 0])) < TOL
    # Omit X, Z or idle, respectively, and a nonzero field can be missed.
    assert np.max(abs(rows[4][:3]-[0, cos(pi*sqrt(5)/2)**2, 0])) < TOL
    assert np.max(abs(rows[3][:3]-[0, 0, cos(pi*sqrt(5)/2)**2])) < TOL
    assert np.max(abs(rows[5][:3]-[sin(sqrt(2)*c)**2, 0, 0])) < TOL
    assert min(rows[4][1], rows[3][2], rows[5][0]) > .05
    print("Each of the three settings is indispensable in this fixed family")
    print("12 sinc variances agree with independent 32-node matrix quadrature")
    low, high = .1+.01, .1+.8*sum(rows[2][:3])/3-.01
    assert low < 117/512 < high
    tails = [np.exp(-2*512*x*x) for x in (117/512-low, high-116/512)]
    assert max(tails) < 1.e-6
    print("512 launches. Mean limits %.7f %.7f. Tail bounds %.4g %.4g" %
          (low, high, *tails))


def dense():
    rng = np.random.default_rng(39672)
    lower, upper = [], []
    for n in range(1, 5):
        d = 2**n
        for visible in range(1, n+1):
            for scale in (.002, .2, 4, 40):
                for _ in range(3):
                    a = rng.normal(size=(d,d)) + 1j*rng.normal(size=(d,d))
                    drift = scale*(a+a.conj().T)/sqrt(2*d)
                    for row in inspect(drift, .73, visible):
                        _, _, e0, ea, var, overlap, _, _ = row
                        lower.append(overlap/(pi*var/12))
                        upper.append(overlap/(sqrt(e0)+sqrt(ea)))
    print("Dense Hermitian drifts, 1 to 4 total sites, all nonempty visible prefixes")
    print("%d axis checks. Min overlap / (pi V/12) %.6f" % (len(lower), min(lower)))
    print("Max overlap / (sqrt(e0)+sqrt(eA)) %.6f" % max(upper))


def local():
    rng = np.random.default_rng(39673)
    n = 4
    print("Pauli sums on 4 sites with 1, 2 or 3 visible")
    print("k  aggregate tests   min sum(V) / stated lower bound")
    for k in range(1, n+1):
        ratios = []
        for visible in (1, 2, 3):
            for _ in range(8):
                coeff = {}
                for _ in range(22):
                    sites = rng.choice(n, rng.integers(1, k+1), replace=False)
                    labels = np.zeros(n, dtype=int)
                    labels[sites] = rng.integers(1, 4, len(sites))
                    coeff[tuple(labels)] = rng.uniform(-.3, .3)
                drift = sum(a*word(labels) for labels, a in coeff.items())
                J = max(sum(abs(a) for w, a in coeff.items() if w[i])
                        for i in range(n))   # Includes hidden sites.
                b = 2*J*sqrt(k*(2*k-1))
                S = sum(np.count_nonzero(w[:visible])*a*a for w, a in coeff.items())
                for t in (.1, .9, 2.4):
                    total, second = 0., 0.
                    for i, axis, _, _, variance, _, m2, m4 in inspect(drift, t, visible):
                        expected = 4*sum(a*a for w, a in coeff.items()
                                         if w[i] not in (0, axis))
                        assert abs(m2 - expected) < TOL
                        assert m4 <= b*b*m2 + TOL
                        assert t*t*m2/(20*(1+(b*t)**2)) <= variance + TOL
                        total += variance
                        second += m2
                    bound = 4*t*t*S/(20*(1+(b*t)**2))
                    assert 4*S-TOL <= second <= 8*S+TOL
                    assert total >= bound-TOL
                    if bound:
                        ratios.append(total/bound)
        print("%d       %2d                 %.6f" % (k, len(ratios), min(ratios)))


if __name__ == "__main__":
    examples()
    dense()
    local()
