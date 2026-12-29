"""Return and single-register tests for R388 Twins. Python 3.11, NumPy."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial
import numpy as np


LEGAL = [0, 4, 6, 7]
I = np.eye(8)
pi = np.pi


def h(q):
    a = np.zeros((8, 8))
    for x in range(8):
        l, m, r = [(x >> j) & 1 for j in (2, 1, 0)]
        a[x ^ 4, x] = np.sqrt(3) * (1 - m)
        a[x ^ 2, x] = 2 * (l * (1 - r) + q * (1 - l) * r)
        a[x ^ 1, x] = np.sqrt(3) * m
    assert np.array_equal(a, a.T)
    return a


def coupled(q):
    return np.kron(h(q), I) + np.kron(I, h(q))


def swap(x, bit=2):
    t = ((x >> 3) ^ x) & bit
    return x ^ (t << 3) ^ t


S = np.eye(64)[[swap(x) for x in range(64)]]


def prop(q, t):
    d, u = np.linalg.eigh(h(q))
    return (u * np.exp(-1j*t*d)) @ u.T


def echo(q, t, left=0, right=0, phases=None):
    state = np.zeros((8, 8), complex)
    state[left, right] = 1
    if phases is None:
        phases = np.ones((2, 2, 2))
    for j, dt in enumerate([t, pi/2, pi/2 - t]):
        u = prop(q, dt)
        state = u @ state @ u.T
        if j < 2:
            idx = (np.arange(8) >> 1) & 1
            state *= phases[j, idx[:, None], idx[None, :]]
            state = (S @ state.ravel()).reshape(8, 8)
    return abs(state)**2


def tests():
    d1 = np.diag([-1 if x in (2, 3) else 1 for x in range(8)])
    d3 = np.diag([-1 if x in (1, 5) else 1 for x in range(8)])
    for D, k in [(d1, 1), (d3, 4)]:
        assert np.array_equal(D @ h(-1) @ D, h(1))
        g = np.kron(D, D)
        s = np.eye(64)[[swap(x, k) for x in range(64)]]
        assert np.array_equal(g @ s, s @ g)
    print("End-only gauge obstructions: both passed")
    for q in (-1, 1):
        m = np.zeros((8, 8), complex)
        for x in range(8):
            rev = int(f"{x:03b}"[::-1], 2) ^ 7
            m[rev, x] = 1j * (1 if x in LEGAL else q)
        assert np.allclose(m, prop(q, pi/2))
        for ta in np.linspace(0, pi/2, 49):
            for a, b in product(range(4), repeat=2):
                u = prop(q, ta)
                w = sum(abs(u[LEGAL[c], LEGAL[a]]*u[LEGAL[d], LEGAL[b]])**2
                        for c, d in product(range(4), repeat=2) if abs(c-d)==2)
                res = echo(q, ta, LEGAL[a], LEGAL[b])
                assert abs(res[LEGAL[a], LEGAL[b]] - (1+(q-1)*w)**2) < 1e-12
                assert abs(res[np.ix_(LEGAL, LEGAL)].sum()-1) < 1e-12
                x = np.sin(ta)**2*np.cos(ta)**2
                if (a,b)==(0,2):
                    assert abs(w-(1-10*x+38*x*x-36*x**3)) < 1e-12
                if (a,b)==(0,0):
                    assert abs(w-6*x*x*(1-2*x)) < 1e-12
        p = echo(q, pi/4)
        print(f"q={q:+d} blank roots, standard swaps: both blank {p[0,0]:.8f}, "
              f"first 110 {p[6].sum():.8f}")
        rng = np.random.default_rng(388)
        for _ in range(128):
            phases = np.exp(2j*pi*rng.random((2,2,2)))
            for b in LEGAL:
                p = echo(q, pi/4, right=b, phases=phases)
                assert abs(p[6].sum()-(3/16 if q==-1 else 0)) < 1e-12
        p = echo(q, pi/12, right=6)[0,6]
        print(f"q={q:+d} offset pair, pi/12: return {p:.10f}")
        assert abs(p-(225/262144 if q==-1 else 1)) < 1e-12
    print("1568 mirror-return cases and 1024 phased swaps passed")


def moments(q, j, steps, start):
    # Integer moments of den(j) * H via a diagonal similarity.
    den, num = j.denominator, j.numerator
    adj = []
    for x in range(64):
        es = [(swap(x), num)]
        for offset in (0, 3):
            a,b,c = [(x >> (k+offset)) & 1 for k in (2,1,0)]
            if not b:
                es.append((x ^ (4<<offset), den*(1+2*a)))
            if b:
                es.append((x ^ (1<<offset), den*(1+2*c)))
            if a!=c:
                es.append((x ^ (2<<offset), den*2*(1 if a else q)))
        adj.append(es)
    v = [int(i == start) for i in range(64)]
    out = [1]
    for _ in range(steps):
        w = [0]*64
        for i,row in enumerate(adj):
            for y,c in row:
                w[y] += c*v[i]
        out.append(w[start])
        v=w
    return out


def derivative(seq,k):
    return (-1)**(k//2)*sum((-1)**i * comb(k,i) * seq[i]*seq[k-i]
                             for i in range(k+1))


def onset():
    for j in range(9):  # interpolate polynomials of degree at most eight
        a,b = [moments(q,Q(j),8,6) for q in (-1,1)]
        diff = [derivative(a,k)-derivative(b,k) for k in range(0,9,2)]
        assert diff==[0,0,0,0,-384*j**4]
    print("Autonomous onset from 000,110: line minus triangle = -J^4 t^8 / 105 + O(t^10)")


def certify(q, j, t, start, n, lo, hi):
    s = moments(q, j, n, start)
    r = t/j.denominator
    re = im = 0
    for k in range(n, -1, -1):
        re, im = s[k]+r*im/(k+1), -r*re/(k+1)
    tail = ((6+abs(j))*t)**(n+1)/factorial(n+1)
    p = re*re+im*im
    err = tail*(2+tail)
    assert Q(lo) < p-err and p+err < Q(hi)
    v,u = np.linalg.eigh(coupled(q)+float(j)*S)
    direct = abs(u[start]**2 @ np.exp(-1j*float(t)*v))**2
    assert abs(direct-float(p)) < 1e-12
    print(f"Start {start:06b}, J={j}, t={t}, q={q:+d}: {lo} < P < {hi}")


if __name__ == "__main__":
    tests()
    onset()
    certify(-1,Q(3,2),Q(51,8),6,200,"0.021325","0.021326")
    certify(+1,Q(3,2),Q(51,8),6,200,"0.482950","0.482951")
    certify(-1,Q(17,8),Q(125,8),0,420,"0.263891","0.263892")
    certify(+1,Q(17,8),Q(125,8),0,420,"0.682463","0.682464")
