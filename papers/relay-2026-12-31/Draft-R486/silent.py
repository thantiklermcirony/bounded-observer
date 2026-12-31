"""Check the sharp silent-call horizon. Run beside the extracted Draft-R485."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'Draft-R485'))
from delay import basis


def choi(h):
    F = basis(h)
    shift = sum(np.kron(a.T, b) for a, b in zip(F, np.roll(F, -1, axis=0)))
    assert np.allclose(shift, shift.conj().T)
    assert abs(np.linalg.norm(shift) - h) < 1e-10
    silent = np.eye(h*h)/h
    branches = [(silent+s*shift/(2*h*h))/2 for s in (-1, 1)]
    for C in branches:
        assert np.linalg.eigvalsh(C).min() >= 1/(4*h)-1e-11
    assert np.allclose(sum(branches), silent)
    assert np.allclose(silent.reshape(h,h,h,h).trace(axis1=1,axis2=3), np.eye(h))


def probability(h, signs):
    n = h*h
    # Vector in HS coordinates rescaled to start at e0. Entry 0 gives trace.
    v = [Q(1)] + [Q(0)]*(n-1)
    for s in signs:
        if not s:  # An ignored call, not a selected branch
            v = [v[0]] + [Q(0)]*(n-1)
        else:
            t = [s*x/(4*n) for x in v]
            t[-1] += v[0]/2
            v = t[-1:] + t[:-1]
    return v[0]


def exhaustive(h):
    m = h*h
    a = Q(1,2*m)**m
    count = 0
    change = Q(0)
    for n in range(m+1):
        total = Q(0)
        for w in product([-1,1], repeat=n):
            p = probability(h,w)
            total += p
            sign = (-1)**w.count(-1)
            assert p == (1+(n==m)*a*sign)/2**n
            for cut in range(n+1):
                z = probability(h,w[:cut]+(0,)+w[cut:])
                miss = (n==m and 0<cut<m)
                assert p-z == (a*sign/2**m if miss else 0)
                if cut==1 and n==m:
                    change += sign*(p-z)
                count += 1
        assert total == 1
    assert change == a
    print('h',h,'insertion comparisons',count,'first change at',m+1,'parity gap',change)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    for h in range(2,11):
        choi(h)
    print('18 Choi matrices bounded below, silent sums trace preserving.')
    for h in (2,3):
        exhaustive(h)
    for h in range(1,101):
        for k in range(1,h+1):
            assert h*h-k*(k-1)+k <= h*h+1
    print('5050 dimension checks passed.')
