"""A fixed-sample threshold for the two specified, independently reset devices.
Every probability comparison uses integer counts and rational bounds."""
from fractions import Fraction as F
from math import comb, isqrt

if not __debug__:
    raise RuntimeError('Enable assertions')

scale = 10**18
q = isqrt(5*scale*scale)
assert q*q < 5*scale*scale < (q+1)*(q+1)
p0 = F(1,8)
p1lo = (19-3*F(q+1,scale))/32
p1hi = (19-3*F(q,scale))/32
risk = F(1,100)


def cdf(n,p):
    """Entry k is P[X < k] for n Bernoulli samples."""
    a,b = p.numerator,p.denominator
    d = b**n
    u = 0
    ans = [F(0)]
    for k in range(n+1):
        u += comb(n,k) * a**k * (b-a)**(n-k)
        ans.append(F(u,d))
    assert ans[-1] == 1
    return ans


def first():
    ruled = 0
    for n in range(1,139):
        c, upper, lower = (cdf(n,p) for p in (p0,p1lo,p1hi))
        for k in range(n+2):
            assert lower[k] <= upper[k]
            wrong0 = 1-c[k]
            if wrong0 <= risk and upper[k] <= risk:
                print('First fixed deterministic upper-count threshold')
                print('Trajectories',n,'call echo split if matches >=',k)
                print('Wrong under common, exact rational',wrong0)
                print('Wrong under common %.12f' % float(wrong0))
                print('Wrong under echo split %.12f' % float(upper[k]))
                print('Certified bracket width below 10^-16:',upper[k]-lower[k]<F(1,10**16))
                print('Rejected candidate thresholds before this one',ruled)
                return n,k
            assert wrong0 > risk or lower[k] > risk
            ruled += 1
    raise AssertionError('No test found')


if __name__ == '__main__':
    first()
