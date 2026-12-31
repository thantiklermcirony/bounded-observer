"""Exact binomial witnesses. Small support enumeration is a check, not the proof."""
from math import comb,factorial,prod
from fractions import Fraction as F

def threshold(k,a,b,signed=False):
    s=min(2*a,2*b,a+b-1)
    return min(s,k) if signed else min(s,2*k,k+b-1)

def parameters(k,a,b,signed):
    n=threshold(k,a,b,signed)
    for start in (0,1):
        roots=range(start,n+1,2)
        if len(roots)>a or n+1-len(roots)>b:continue
        factors=[]
        for r in roots:
            factors.extend([(1,-r)]*(2 if signed and 0<r<n else 1))
            if signed and r==n:factors[-1]=(-1,r)
        if len(factors)<=k:
            return n,start,factors+[(0,1)]*(k-len(factors))
    raise AssertionError((k,a,b,signed))

def test(k,a,b,signed):
    n,start,factors=parameters(k,a,b,signed)
    sums=[0,0]
    signal=[0,0]
    gain=k*n
    for j in range(n+1):
        weight=comb(n,j)
        lost=(j%2==start)
        vals=[m*j+c for m,c in factors]
        assert sum(abs(x) for x in vals)<=gain
        if signed:assert prod(vals)>=0
        assert (min(map(abs,vals))==0)==lost
        sums[lost]+=weight
        signal[lost]+=weight*vals[0]**n
    assert sums==[2**(n-1)]*2
    assert abs(signal[1]-signal[0])==factorial(n)
    return F(factorial(n),2**(n-1)*gain**n)

def main():
    count=0
    for n in range(1,33):
        for m in range(n+1):
            v=sum((-1)**j*comb(n,j)*j**m for j in range(n+1))
            assert v==((-1)**n*factorial(n) if m==n else 0)
    print('Alternating moment identity checked exactly through order 32.')
    for k in range(1,17):
        for a in range(1,19):
            for b in range(1,19):
                for signed in [False,True]:
                    test(k,a,b,signed)
                    count+=1
    print(count,'integer-grid witnesses checked, both promises.')
    print(' k   a   b   unknown  oriented   unknown first signal')
    for k,a,b in [(1,1,1),(3,2,2),(3,3,3),(3,3,4),(3,4,3),(3,4,4),(6,5,7),(7,9,9)]:
        print(f'{k:2d}  {a:2d}  {b:2d}   {threshold(k,a,b):4d}     {threshold(k,a,b,True):4d}      {test(k,a,b,False)}')
if __name__=='__main__':main()
