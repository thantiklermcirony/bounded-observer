"""R479. Exact outward bounds and independent simulation, with no delays.
Use Python 3.11 with NumPy. Only the diagnostics require NumPy.
"""
from itertools import product
from math import isqrt
from collections import defaultdict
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


def certify():
    h = iv(6).root()/8
    p = (1-(1+h)*(1+h)/4).root()
    beta = (iv(5)/54).root()
    co = {}
    counts = [0, 0, 0]
    for j, (delta, sign) in enumerate(product((1, -1), repeat=2)):
        mag = (iv(2 if delta == 1 else 58)/3).root()
        g = sign*mag/8
        q = (1-(1+g)*(1+g)/4).root()
        c = -delta*sign*beta/(2*mag)
        for e, r in product((1, -1), repeat=2):
            k = tuple(-e if m == 0 else r if m == j+1 else 0 for m in range(5))
            a = c*(iv(1)/4+e*r*(iv(5)/2-h-g-h*g)/(16*p*q))
            b = c*(e*(h-1)/(8*p)+r*(g-1)/(8*q))
            assert k not in co
            co[k] = (a, b)
            assert a.lo*a.hi > 0 and b.lo*b.hi > 0
            if a.lo*10000 > 866*U:
                assert min(abs(b.lo), abs(b.hi))*10000 > 500*U
                counts[0] += 1
            elif a.hi*10000 < -800*U and a.lo*10000 > -846*U:
                assert max(abs(b.lo), abs(b.hi))*10000 < 465*U
                counts[1] += 1
            else:
                assert max(abs(a.lo), abs(a.hi))*10000 < 172*U
                assert max(abs(b.lo), abs(b.hi))*10000 < 109*U
                counts[2] += 1
    assert counts == [2, 2, 12]
    for k, (a, b) in co.items():
        f, g = co[tuple(-x for x in k)]
        assert (a.lo, a.hi, b.lo, b.hi) == (f.lo, f.hi, -g.hi, -g.lo)
    print("class counts and symmetries passed", counts)
    u = 2*(866**3-846**3-6*172**3)
    v = 2*(500**2*866-465**2*846-6*109**2*172)
    assert v > u > 0
    print("strict lower bound numerators at n=3 / 10^12", u, v)
    terms = dict.fromkeys(co, iv(1))
    print("n       A_n * 10^15 endpoints       B_n * 10^15 endpoints")
    for n in range(2, 8):
        A, B = iv(0), iv(0)
        for k, (a, b) in co.items():
            A += terms[k]*a*a
            B += terms[k]*b*b
            terms[k] *= a
        print(n, A.bounds(15), B.bounds(15))
    return {k: (a.mid(), b.mid()) for k, (a, b) in co.items()}


def physical(co):
    """Both coherences checked with explicit 40-component states."""
    import numpy as np
    x = np.array([[0., 1.], [1., 0.]])
    z = np.diag([1., -1.])
    eye = np.eye(2)
    v = np.array([2., 1., 1., 1., 1.])/np.sqrt(8)
    chi = np.kron(x, eye)
    hop = np.kron(x, x)
    S = np.zeros((40, 40))
    for branch, a in enumerate((-1, 1)):
        for j, m in enumerate((chi, -a*hop, -hop, -chi,
                               (-2*chi+np.sqrt(5)*np.kron(z, eye))/3)):
            k = 20*branch+4*j
            S[k:k+4, k:k+4] = m
    R = np.kron(eye, np.kron(2*np.outer(v, v)-np.eye(5), np.eye(4)))
    W = (np.eye(40)-1j*R)@(np.eye(40)+1j*S)/2
    assert np.linalg.norm(W.conj().T@W-np.eye(40)) < 1.e-13
    read = np.kron(x, np.eye(20))
    _, basis = np.linalg.eigh(7*x+np.sqrt(5)*z)
    w, u = basis.T
    if u@x@w < 0:
        w = -w
    left = np.kron(v, np.kron(u, eye[0]))
    right = np.kron(v, np.kron(w, eye[0]))
    state = np.column_stack([np.r_[left, phase*right] for phase in (1, -1j)])/np.sqrt(2)
    theta = np.arccos((8+np.sqrt([6., 2/3, 2/3, 58/3, 58/3])*[1, 1, -1, 1, -1])/16)
    for t in range(257):
        pred = sum((a+b)*np.exp(1j*t*(theta@k)) for k, (a, b) in co.items())
        actual = np.diag(state.conj().T@read@state)
        assert np.max(np.abs(actual-[pred.real, pred.imag])) < 1.e-11
        state = W@state
    print("514 direct checks of the Z_a mean with phase 1 or -i passed")


def test_moments(co):
    """Enumerate frequency sums over replicas without assuming alignment."""
    def spectrum(n, odd):
        out = {(0, 0, 0, 0, 0): 1.}
        for j in range(n):
            new = defaultdict(complex)
            for s, value in out.items():
                for k, (a, b) in co.items():
                    key = tuple(x+y for x, y in zip(s, k))
                    new[key] += value*(-1j*b if (odd and j == 0) else a)
            out = new
        return out

    def independent_test(rows, counts, gs):
        # Sum over compatible frequencies of the independent counters.
        out = {(0,)*(5*len(rows[0])): 1.}
        for j, (row, n) in enumerate(zip(rows, counts)):
            new = defaultdict(complex)
            for k, value in spectrum(n, j in gs).items():
                shift = tuple(x*y for x in row for y in k)
                for s, old in out.items():
                    key = tuple(x+y for x, y in zip(s, shift))
                    new[key] += value*old
            out = new
        return out.get((0,)*(5*len(rows[0])), 0.)

    for rows, d in ((((1, 0), (0, 1), (1, 1)), (1, 1, -1)),
                    (((1, 0), (1, 1), (0, 1)), (1, -1, 1)),
                    (((2,), (3,)), (3, -2)),
                    (((1,), (3,), (4,)), (1, 1, -1))):
        ns = tuple(map(abs, d))
        n = sum(ns)
        A = sum(a**n for a, b in co.values())
        B = sum(b*b*a**(n-2) for a, b in co.values())
        got = [independent_test(rows, ns, ())]
        assert abs(got[0]-A) < 1.e-16
        for j in range(1, len(d)):
            got.append(independent_test(rows, ns, (0, j)))
            assert abs(got[-1]+(1 if d[j] > 0 else -1)*B) < 1.e-16
        print("rows", rows, "F then paired G", [f"{v.real:.10g}" for v in got])
    assert independent_test(((1, 0), (0, 1), (2, 1)), (1, 1, 1), ()) == 0

    # At these two triples a single real bias per bank already suffices.
    bias = (0.5, 0.25, 0.125)
    raw = []
    for rows in (((1, 0), (0, 1), (1, 1)), ((1, 0), (1, 1), (0, 1))):
        total = 0j
        for flags in product((0, 1), repeat=3):
            gs = tuple(j for j in range(3) if flags[j])
            factor = 1.
            for j in gs:
                factor *= bias[j]
            total += factor*independent_test(rows, (1, 1, 1), gs)
        raw.append(total)
    B3 = sum(b*b*a for a, b in co.values())
    assert abs(raw[0]-raw[1]+2*B3*bias[0]*(bias[1]-bias[2])) < 1.e-16
    print("single setting, before normalization", [f"{x.real:.10g}" for x in raw])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    modes = certify()
    physical(modes)
    test_moments(modes)
