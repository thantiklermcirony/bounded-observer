"""Exact integer certificates for the two-probe filter in Return.md."""
from fractions import Fraction as F
from math import isqrt

def masses(n,a,b):
    out=[b**n]
    for k in range(n):
        r=out[-1]*a*(n-k)
        assert r%(b*(k+1))==0
        out.append(r//(b*(k+1)))
    assert sum(out)==(a+b)**n
    return out

def certify(n,j,goal,above):
    # Honest probabilities P and reference Q. A gain above j is one.
    # For k<=j multiply the gain at j by (21/29)^(j-k).
    P=masses(n,29,7)
    Q=masses(n,3,1)
    massP=36**n;massQ=4**n
    topP=F(sum(P[j+1:]),massP)
    topQ=F(sum(Q[j+1:]),massQ)
    # The same integer sum enters the first moment under P and second under Q.
    # Use Pk = Qk * (29/3)^k * 7^(n-k) before normalization.
    s=0
    base=1
    for k in range(j+1):
        s=s*441+Q[k]*base
        base*=841
    bottomQ=F(s,841**j*massQ)
    bottomP=bottomQ*F(P[j]*massQ,Q[j]*massP)
    r2=(F(1,100)-topQ)/bottomQ
    assert F(21,29)**2<=r2<=1
    scale=10**12
    lo=F(isqrt(r2.numerator*scale**2//r2.denominator),scale)
    hi=lo+F(1,scale)
    assert lo**2<=r2<hi**2
    a=(topP+lo*bottomP)**2
    b=(topP+hi*bottomP)**2
    assert (a>goal if above else b<goal)
    assert topQ+lo**2*bottomQ<=F(1,100)
    print(n,'pivot',j,'gain down',f'{float(lo):.12f}','power between',
          f'{int(a*10**9)/10**9:.9f}',f'{(int(b*10**9)+1)/10**9:.9f}')

for percent,start,j0,j1 in [(80,692,546,547),(90,852,669,669),(95,998,781,781),(99,1312,1021,1021)]:
    print('Target',percent,'percent at one percent reference risk')
    certify(start-1,j0,F(percent,100),False)
    certify(start,j1,F(percent,100),True)
certify(1000,783,F(95,100),True)
