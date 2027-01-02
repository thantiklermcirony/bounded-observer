"""Two-sided performance certificate for a fixed, six-bin decision. Python 3.11+."""
from fractions import Fraction as F
from math import comb
import sys

N = 6700
P = tuple(F(k,1024) for k in (256,64,400,196,9,99))
GAP = F(3533,100000)
RADIUS = F(2074,100000)


def upper_tail(k, p):
    """Upper bound on Pr[Bin(N,p) >= k] by the first term and a geometric series."""
    if k > N:
        return F(0)
    assert 0 < p < 1 and 0 < k <= N
    a,b = p.numerator,p.denominator
    first = F(comb(N,k)*a**k*(b-a)**(N-k),b**N)
    ratio = F((N-k)*a,(k+1)*(b-a))
    assert 0 <= ratio < 1
    return first/(1-ratio)


def certify():
    assert sum(P)==1
    x = GAP
    assert F(35,1000)<x<F(36,1000) and 6144*x**3-6800*x**2+2072*x-65 < 0
    ideal,small = F(0),F(0)
    for mask in range(1,63):
        p = sum(t for i,t in enumerate(P) if mask & (1<<i))
        k = (N*(p+RADIUS))//1
        ideal += upper_tail(k+1,p)
        if p+GAP<1:
            small = max(small,upper_tail(N-k,1-p-GAP))
        else:
            assert p+GAP > 1
    assert ideal < F(96,10000) and small < F(97,10000)
    print(f'{N} independent shots. Accept monitor region at empirical TV <= {RADIUS}.')
    print(f'Ideal outside region <= {float(ideal):.10f}, rigorously below 0.0096.')
    print(f'Any fixed three-state law inside <= {float(small):.10f}, rigorously below 0.0097.')


def in_region(counts):
    if len(counts)!=6 or any(type(n) is not int or n<0 for n in counts) or sum(counts)!=N:
        raise ValueError('Expected six nonnegative counts summing to 6700.')
    return sum(abs(F(n,N)-p) for n,p in zip(counts,P)) <= 2*RADIUS


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    certify()
    assert in_region([1675,419,2617,1282,59,648])
    assert not in_region([1675,419,2617,1045,296,648])
    if len(sys.argv)>1:
        print('Inside region' if in_region([int(n) for n in sys.argv[1:]]) else 'Outside region')
