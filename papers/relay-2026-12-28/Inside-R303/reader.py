"""R303. One adaptive prefix, two phase settings and the full transcript.

Implementation from the mathematical specification in Count the telling.
The matrix products operate on Python integers with 30 fractional digits.
The proof in Reader.md bounds truncation and conversion errors.
"""
from decimal import Decimal as Dec, getcontext
from math import isqrt
import numpy as np

Q = 10**30
getcontext().prec = 45
SQ2 = isqrt(2*Q*Q)


def zeros(shape):
    return np.zeros(shape, dtype=object)


def mul(X, Y):
    a, b = X
    c, d = Y
    return (a@c-b@d)//Q, (a@d+b@c)//Q


def power32(X):
    for _ in range(5):
        X = mul(X, X)
    return X


def evolution(H):
    """Scale by 32, use degree 24, square back."""
    assert max(abs(H).sum(1)) <= 16*Q
    a = Q*np.eye(len(H), dtype=object)
    b = zeros(a.shape)
    re, im = a, b
    for r in range(1, 25):
        a, b = (H@b)//(32*r*Q), (-H@a)//(32*r*Q)
        re, im = re+a, im+b
    return power32((re, im))


def sites(w):
    return [s for s in range(256) if s.bit_count() == w]


def beat(w):
    labels = sites(w)
    fields = [isqrt(k*Q*Q) % Q for k in (2, 3, 5, 7, 11, 13, 17, 19)]
    H = zeros((len(labels), len(labels)))
    K = zeros(H.shape)
    for i, x in enumerate(labels):
        for j in range(8):
            if not (x >> j) & 1:
                continue
            H[i, i] += (4*fields[j])//5
            K[i, i] += (13*Q//10)*((x >> ((j+1)%8)) & 1)
            for step in (-2, -1, 1, 2):
                dest = 1 << ((j+step)%8)
                if not dest & x:
                    H[i, labels.index(x - (1 << j) + dest)] = (
                        Q if abs(step) == 1 else 3*Q//5)
    assert (H == H.T).all()
    return power32(mul(evolution(H), evolution(K)))


def norm2(A):
    x, y = A
    return x*x+y*y


def branch():
    gates = {w:beat(w) for w in range(1, 5)}
    w = 4
    state = Q*np.eye(70, dtype=object), zeros((70, 70))
    pulse = {}
    for t in range(1, 49):
        before = mul(gates[w], state)
        bit = 1 << ((t-1)%8)
        hit = [i for i, s in enumerate(sites(w)) if s & bit]
        if t in (2, 7, 16):
            to = [sites(w-1).index(sites(w)[i]-bit) for i in hit]
            state = tuple(zeros((len(sites(w-1)), 70)) for _ in range(2))
            for target, source in zip(state, before):
                target[to] = source[hit]
            w -= 1
            if t == 16:
                mass = int(norm2(state).sum())
        else:
            if t in (17, 21):
                pulse[t] = tuple(a[hit[0]].copy() for a in before)
            for a in before:
                a[hit] = 0
            state = before
    return mass, pulse[17], pulse[21], norm2(state).sum(0)


def info(weights, scale):
    q = [Dec(int(a))/Dec(scale) for a in weights]
    assert min(q)>Dec("1e-14") and max(q)<1
    mean = sum(q)/70
    return (sum(x*x.ln() for x in q)/70-mean*mean.ln())/Dec(2).ln()


def main():
    mass, A, B, v = branch()
    a, b = norm2(A), norm2(B)
    base = sum(info(z, Q**2) for z in (a, b, v))
    x, y = A
    u, w = B
    cross = x*u+y*w+x*w-y*u
    print("Prefix 2,7,16 frequency %.12f" % (mass/(70*Q**2)))
    print("Count contribution on affected histories %.12f bits" % base)
    for levels in (7, 8, 9, 17, 0):
        if levels == 7:
            num, den = 37, 40  # strict upper bound for seven levels
        elif levels:
            l = [min(j+1,levels-j) for j in range(levels)]
            num = sum(i*j for i,j in zip(l,l[1:]))
            den = sum(i*i for i in l)
        else:
            num, den = 1, 1
        diagonal = (a+b+v)*(Q*den**2)
        offset = cross*(SQ2*num**2)
        gain = sum(info(diagonal+sign*offset, 2*Q**3*den**2)
                   for sign in (1, -1))-base
        print("%s  visibility %d/%d  gain %+.12f bits" %
              ("7 upper" if levels==7 else (str(levels) if levels else "ideal"), num, den, gain))
        if levels==7:
            assert gain<Dec("-0.000001")
        if levels==8:
            assert gain>Dec("0.000000015")
        if levels==9:
            assert gain>Dec("0.000001")
        if levels==17:
            assert gain>Dec("0.000008")


if __name__ == "__main__":
    main()
