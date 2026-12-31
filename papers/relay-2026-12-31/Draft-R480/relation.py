"""R480. Cross-source displays at minimal clock relations, with no delays.
Use Python 3.11 with NumPy. Only the diagnostics require NumPy.
"""
from itertools import product
from math import isqrt, comb
import os

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"

U = 1 << 192


def iv(x):
    return x if isinstance(x, I) else I(x*U, x*U)


class I:
    """Integer endpoints in units of 2^-192."""

    def __init__(self, lo, hi):
        assert type(lo) is int and type(hi) is int and lo <= hi
        self.lo, self.hi = lo, hi

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __add__(self, y):
        y = iv(y)
        return I(self.lo+y.lo, self.hi+y.hi)

    __radd__ = __add__

    def __sub__(self, y):
        return self + (-iv(y))

    def __rsub__(self, y):
        return iv(y) - self

    def __mul__(self, y):
        y = iv(y)
        q = [a*b for a in (self.lo, self.hi) for b in (y.lo, y.hi)]
        return I(min(q)//U, -(-max(q)//U))

    __rmul__ = __mul__

    def __truediv__(self, y):
        y = iv(y)
        assert y.lo > 0
        return self * I(U*U//y.hi, -(-U*U//y.lo))

    def root(self):
        assert self.lo > 0
        return I(isqrt(self.lo*U), isqrt(self.hi*U)+1)

    def bounds(self, digits):
        return self.lo*10**digits//U, -(-self.hi*10**digits//U)

    def mid(self):
        return (self.lo+self.hi)/(2*U)


def powi(x, n):
    v = iv(1)
    for _ in range(n):
        v = v*x
    return v


def mag(x):
    return max(abs(x.lo), abs(x.hi))


def opposite(k):
    return tuple(-j for j in k)


def harmonics():
    root = iv(6).root()
    ux, uz = 7*iv(1)/(3*root), iv(5).root()/(3*root)
    pos = []
    for delta, sign in product((1, -1), repeat=2):
        a = (iv(10)-iv(28)*delta/3).root()
        inv = iv(sign)/a
        w = (1+(root-2*delta*ux)*inv)/4
        rho = (ux+(root*ux-2*delta)*inv)/4
        zeta = uz*(1+root*inv)/4
        pos.append((sign*a, delta, w, rho, zeta))
    neg = [(root-2*tau, tau) for tau in (1, -1)]
    angles = [root]+[item[0] for item in pos+neg]
    X, Y, Z = {}, {}, {}

    def put(table, left, right, d, e):
        h, g = angles[left]/8, angles[right]/8
        p = (1-(1+h)*(1+h)/4).root()
        q = (1-(1+g)*(1+g)/4).root()
        for i, j in product((1, -1), repeat=2):
            k = tuple(-i if l == left else j if l == right else 0 for l in range(7))
            c = d*(iv(1)/2+i*(h-1)/(4*p))*(iv(1)/2+j*(g-1)/(4*q))
            assert k not in table
            table[k] = c+i*j*(e-h*g*d)/(8*p*q)

    for l, (_, delta, w, rho, zeta) in enumerate(pos, 1):
        put(X, 0, l, w, 3*w/4)
        for m, (_, tau) in enumerate(neg, 5):
            d = (w+tau*delta*rho)/2
            e = d-tau*delta*(5*rho/36+iv(5).root()*zeta/18)/2
            put(Z, m, l, d, e)
    for m in (5, 6):
        put(Y, 0, m, iv(1)/2, iv(3)/8)
    assert [len(s) for s in (X, Y, Z)] == [16, 8, 32]
    assert len(X.keys() | Y.keys() | Z.keys()) == 56
    for table in X, Y, Z:
        assert all(c.lo*c.hi > 0 and opposite(k) in table for k, c in table.items())
        assert sum(table.values()).lo <= U <= sum(table.values()).hi
    return angles, X, Y, Z


def certify(X, Y, Z):
    for table, coef, pairs, total in [(X, 322, 39, 66), (Y, 355, 39, 76), (Z, 320, 47, 73)]:
        assert all(mag(c)*1000 < coef*U for c in table.values())
        pp = [mag(c*table[opposite(k)]) for k, c in table.items() if k > opposite(k)]
        assert max(pp)*1000 < pairs*U and sum(pp)*1000 < total*U
    assert all(sum(map(mag, t.values()))*1000 < 1002*U for t in (X, Y))
    assert all(c.lo > 0 for c in Y.values())

    # Keys identify the two dominant pairs in descending order of pair product.
    def top(table, i, j):
        k = tuple(1 if l == i else -1 if l == j else 0 for l in range(7))
        return table[k], table[opposite(k)]

    def tail(table, indices, cap, total):
        exc = set()
        for i, j in indices:
            k = tuple(1 if l == i else -1 if l == j else 0 for l in range(7))
            exc.update((k, opposite(k)))
        rest = {k: c for k, c in table.items() if k not in exc}
        assert all(mag(c)*1000 < cap*U for c in rest.values())
        assert sum(mag(c*rest[opposite(k)]) for k, c in rest.items())*1000 < 2*total*U

    x1, x2 = top(X, 0, 3), top(X, 0, 1)
    y1, y2 = top(Y, 0, 6), top(Y, 0, 5)
    z1, z2 = top(Z, 6, 3), top(Z, 5, 1)
    assert all(c.lo > 0 for c in x1+x2+y1+y2+z1+z2)
    assert all(a.hi < b.lo for a, b in zip(x1, y1))
    assert x1[0].lo*1000 > 321*U and (x1[0]*x1[1]).lo*1000 > 38*U
    assert x2[0].hi*1000 < 293*U and x2[1].hi*1000 < 86*U
    assert (x2[0]*x2[1]).hi*1000 < 25*U
    assert y2[0].lo*1000 > 354*U and y2[1].lo*1000 > 101*U
    assert (y2[0]*y2[1]).lo*1000 > 35*U
    assert z1[0].lo*1000 > 319*U and (z1[0]*z1[1]).lo*1000 > 46*U
    tail(X, ((0, 3), (0, 1)), 62, 2)
    tail(Z, ((6, 3), (5, 1)), 88, 4)
    assert 132*152 < 38*1000 and 39*39 < 46*1000 and 322*355 < 319*1000
    print("Coefficient and pair inequalities passed for all three lists.")


def moment(t, a, b):
    return sum(powi(c, a)*powi(t[opposite(k)], b) for k, c in t.items())


def limits(X, Y, Z, a, b):
    n = a+b
    s = 2**n
    x, y, z = [moment(t, a, b) for t in (X, Y, Z)]
    trace = (1+z)/s
    norm = ((1+z)*(1+z)+(y-x)*(y-x)).root()/s
    assert 0 < x.lo <= x.hi < y.lo and (z-x*y).lo > 0
    assert norm.lo > trace.hi
    gap = norm-trace
    print("profile", a, b, "outward endpoints times 10^15")
    for label, val in [("x", x), ("y", y), ("z", z), ("Tr", trace),
                       ("norm", norm), ("gain", gap)]:
        print(label, val.bounds(15))
    # Trace distance of the two basis-conditioned display states.
    tv = iv(0)
    for j in range(n+1):
        diff = moment(Y, j, n-j)-moment(X, j, n-j)
        assert diff.lo*diff.hi > 0
        tv += comb(n, j)*(diff if diff.lo > 0 else -diff)/(2*s)
    print("basis TV", tv.bounds(15))
    print("TV loss at full gain", ((y-x)/s).bounds(15))
    print("remaining TV", (tv-(y-x)/s).bounds(15))
    return x, y, z


def motion(angles, X, Y, Z, lim):
    import numpy as np
    phase = np.arccos([(8+lam.mid())/16 for lam in angles])
    eye = np.eye(2)
    x = eye[::-1]
    z = np.diag([1., -1.])
    v = np.array([2., 1., 1., 1., 1.])/np.sqrt(8)
    spin = np.sqrt([(1+np.sqrt(5/54))/2, (1-np.sqrt(5/54))/2])
    R = np.kron(2*np.outer(v, v)-np.eye(5), np.eye(4))
    chi, move = np.kron(x, eye), np.kron(x, x)

    def step(sig, a):
        S = np.zeros((20, 20))
        phase_op = (-2*chi+np.sqrt(5)*np.kron(z, np.diag([1., sig])))/3
        for j, h in enumerate((chi, -a*move, -move, -chi, phase_op)):
            S[4*j:4*j+4, 4*j:4*j+4] = h
        W = (np.eye(20)-1j*R)@(np.eye(20)+1j*S)/2
        assert np.linalg.norm(W.conj().T@W-np.eye(20)) < 1.e-13
        return W

    # Four independent evolutions in the invariant X_b=+, spin-two=+ sectors.
    steps = np.array([step(sig, a) for sig in (1, -1) for a in (-1, 1)])
    vec = np.broadcast_to(np.kron(v, np.kron(spin, eye[0])), (4, 20))
    width = 65536
    raw = np.empty((3*width, 2, 2), complex)
    for t in range(len(raw)):
        raw[t] = vec[:2]@vec[2:].conj().T/2
        vec = (steps@vec[..., None])[..., 0]
    # Row = positive-source ket sector, column = negative-source bra sector.
    assert np.max(np.abs(raw[:, 0, 0]-.5)) < 3.e-11
    one = {(0,)*7: iv(1)}
    tables = (one, {opposite(k): c for k, c in Y.items()}, X, Z)
    for d, table in enumerate(tables):
        t = np.arange(257)
        pred = sum(c.mid()*np.exp(1j*(phase@k)*t) for k, c in table.items())
        assert np.max(np.abs(pred/2-raw[:len(t), d//2, d%2])) < 1.e-12
    print("Direct propagation of the four carrier vectors, 257 matrix checks passed.")

    freq = np.array([phase@k for tab in tables for k in tab])
    val = np.array([c.mid()/2 for tab in tables for c in tab.values()])
    label = np.repeat(np.arange(4), list(map(len, tables)))

    def spectral(rows, size):
        # Independent finite spectral sum for each display entry.
        n = len(rows)
        shape = [tuple(len(freq) if i == j else 1 for i in range(n)) for j in range(n)]
        def mean(t):
            return np.exp(1j*t*(size-1)/2)*np.sinc(t*size/(2*np.pi))/np.sinc(t/(2*np.pi))
        w = np.ones((len(freq),)*n, dtype=complex)
        ix = np.zeros_like(w, dtype=int)
        for j, sh in enumerate(shape):
            w *= val.reshape(sh)
            ix += ((label//2)*(2**n)+(label%2)).reshape(sh)*(1 << (n-j-1))
        for col in zip(*rows):
            g = sum(c*freq.reshape(sh) for c, sh in zip(col, shape))
            w *= mean(np.remainder(g+np.pi, 2*np.pi)-np.pi)
        part = np.zeros(4**n, complex)
        np.add.at(part, ix.ravel(), w.ravel())
        return part.reshape(2**n, 2**n)

    def direct(rows, size):
        if len(rows[0]) == 1:
            t = np.arange(size)
            reads = [raw[i*t] for i, in rows]
        else:
            assert rows == ((1, 0), (0, 1), (1, 1))
            # Zero padding computes linear convolution in the common sum T+U.
            fft = np.fft.fft(raw[:size], n=2*size, axis=0)
            pair = np.fft.ifft(fft[:, :, :, None, None]*fft[:, None, None, :, :], axis=0)
            return np.einsum("aijkl,amn->ikmjln", pair, raw[:2*size]).reshape(8, 8)/size**2
        n = len(reads)
        eq = "aij,akl->ikjl" if n == 2 else "aij,akl,amn->ikmjln"
        return np.einsum(eq, *reads).reshape(2**n, 2**n)/len(reads[0])

    def nuclear(w):
        return np.linalg.svd(w, compute_uv=False).sum()

    def target(n):
        a, b, c = [p.mid() for p in lim[n]]
        block = np.array([[1., b], [a, c]])/2**n
        ideal = np.zeros((2**n, 2**n), complex)
        ideal[np.ix_([0, -1], [0, -1])] = block
        norm = np.hypot(1+c, b-a)/2**n
        assert abs(nuclear(ideal)-norm) < 1.e-14
        # Measure Y once, X on all the other displays, retain only parity.
        parity = np.array([[0., -1j], [1j, 0.]])
        for _ in range(n-1):
            parity = np.kron(parity, x)
        assisted = sum(abs(np.trace((np.eye(2**n)+q*parity)@ideal))/2 for q in (-1, 1))
        assert abs(assisted-norm) < 1.e-14
        return ideal

    cases = [(((1,), (1,)), width), (((1, 0), (0, 1), (1, 1)), width),
             (((1,), (2,), (3,)), width)]
    print("finite motion, windows starting at zero")
    for rows, size in cases:
        actual = direct(rows, size)
        pred = spectral(rows, size)
        err = np.max(np.abs(pred-actual))
        assert err < 4.e-11, err
        tr = np.trace(actual)
        ideal = target(len(rows))
        print(rows, "width", size, "all entries agree to 4e-11")
        print(f"Tr {tr.real:.10f} {tr.imag:+.10f}i, norm {nuclear(actual):.10f}, "
              f"distance from limit {nuclear(actual-ideal):.10f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    angle_list, pos, neg, cross = harmonics()
    certify(pos, neg, cross)
    values = {n: limits(pos, neg, cross, n-1, 1) for n in (2, 3)}
    motion(angle_list, pos, neg, cross, values)
