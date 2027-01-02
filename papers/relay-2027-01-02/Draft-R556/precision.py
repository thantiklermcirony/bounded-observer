"""Exact finite-cap checks of the bounded polynomial contrasts in Precision.md."""
from fractions import Fraction as Q
from math import ceil, log
from boundary import folded


def polynomial(k):
    a, b = [1], [0,1]
    for _ in range(1,k):
        c = [0]+[2*x for x in b]
        for j,x in enumerate(a):
            c[j] -= x
        a, b = b, c
    return b


def run():
    for L, check in [(8,2790),(18,241994),(35,477247686)]:
        k = L-2
        p, q = [folded(i,k,2,Q(1,2),lambda d:0,60) for i in (L,L+1)]
        assert p[:k] == q[:k]
        coeff = polynomial(k)
        contrast = sum(w*Q(x-y,5**j) for j,(w,x,y) in enumerate(zip(coeff,p,q)))
        assert contrast == 2**(k-1)*Q(2,5)**k
        N = ceil(16*log(20)/float(contrast)**2)
        assert N == check
        print("L",L,"contrast",contrast,"sufficient per state",N)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    run()
