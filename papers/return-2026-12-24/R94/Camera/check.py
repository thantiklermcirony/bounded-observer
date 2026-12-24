"""Offline reanalysis of one measured time-of-flight coincidence matrix."""
from fractions import Fraction as F
from hashlib import sha256
from math import ceil, log2
from pathlib import Path
import gzip
import io
import numpy as np


def load():
    path = Path(__file__).with_name("JSI_Sagnac_80psBin_4bin2Modes_Symmetric.txt.gz")
    raw = gzip.decompress(path.read_bytes())
    assert len(raw) == 5895807
    assert sha256(raw).hexdigest() == "3465d2cc8d06b5daa0c1c6d207844773e514f4b2cfcc002c364fae25123695fc"
    a = np.loadtxt(io.BytesIO(raw), delimiter=",")
    assert a.shape == (801, 801)
    for axis in (a[0,1:], a[1:,0]):
        assert np.array_equal(axis, 80*np.arange(800))
    z = a[1:,1:].astype(np.int64)
    assert z.min() >= 0 and np.array_equal(z, a[1:,1:])
    return z


def match(rows, cols):
    # Pair equal ranks by intersecting cumulative-count intervals.
    u = np.r_[0, rows.cumsum()]
    v = np.r_[0, cols.cumsum()]
    return np.maximum(0, np.minimum.outer(u[1:],v[1:])-np.maximum.outer(u[:-1],v[:-1]))


def table(z):
    return tuple(map(int, z.reshape(2,400,2,400).sum(axis=(1,3)).flat))


def opposite(z):
    a,b,c,d = table(z)
    return F(b+c, a+b+c+d)


def mixed_moment(z):
    axis = np.arange(800, dtype=np.int64)
    return int(axis@z@axis)


def main():
    z = load()
    rows,cols = z.sum(1),z.sum(0)
    n = int(z.sum())
    a,b,c,d = table(z)
    print(f"PASS raw SHA-256 and both 800-bin axes; N={n} counts, 80 ps steps")
    print("rows and columns split at 32000 ps (early, late)")
    print(f"{a} {b}\n{c} {d}")
    x,y = F(a+b,n), F(a+c,n)
    cov = F(a,n)-x*y
    assert cov == F(a*d-b*c,n*n) < 0
    # Four cells recovered exactly from two marginals and indicator covariance.
    joint = x*y+cov
    assert tuple(n*q for q in (joint,x-joint,y-joint,1-x-y+joint)) == (a,b,c,d)
    print(f"early fractions {float(x):.9f}, {float(y):.9f}; binary covariance {float(cov):.9f}")
    expected = x*(1-y)+y*(1-x)
    assert opposite(z)-expected == -2*cov
    print(f"opposite halves measured={float(opposite(z)):.9f}, independent={float(expected):.9f}")
    info = sum(float(p)*log2(p/q) for p,q in zip(
        [F(k,n) for k in (a,b,c,d)], (x*y, x*(1-y), (1-x)*y, (1-x)*(1-y))))
    print(f"binary empirical mutual information={info:.9f} bits")
    swaps = ceil(-n*cov)
    assert 0 < swaps <= min(b,c)
    def sign(k):
        return (a+k)*(d+k)-(b-k)*(c-k)
    assert sign(swaps-1)<0<=sign(swaps)
    print(f"minimum changed partners for nonnegative covariance={2*swaps} ({2*swaps/n:.9%})")

    low = match(rows,cols)
    high = match(rows,cols[::-1])[:,::-1]
    for alt in (low,high):
        assert np.array_equal(alt.sum(1), rows)
        assert np.array_equal(alt.sum(0), cols)
    assert opposite(low)==abs(x-y) and opposite(high)==1-abs(x+y-1)
    print(f"same 800+800 marginals permit [{float(opposite(low)):.9f}, {float(opposite(high)):.9f}] opposite")
    v0,v1,v2 = map(mixed_moment,(low,z,high))
    w = F(v1-v2,v0-v2)
    assert 0<w<1 and w*v0+(1-w)*v2 == v1
    alt_rate = w*opposite(low)+(1-w)*opposite(high)
    assert alt_rate>opposite(z)
    print(f"delay product sums in bin units: ordered {v0}, observed {v1}, reversed {v2}")
    print(f"ordered mixture weight={w}; matching delay covariance permits {float(alt_rate):.9f} opposite")
    print("PASS exact reconstruction, extremal couplings and moment match")


if __name__=="__main__":
    main()
