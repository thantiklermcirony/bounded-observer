"""Enumerate records from three origins and two audit designs. No observations."""
from collections import Counter
from fractions import Fraction as Q

for n in range(1,7):
    N=2**n
    uniform=Counter({x:N for x in range(N)})
    parity=[sum((h&d).bit_count()%2 for h in range(1,N)) for d in range(N)]
    bit=[sum((d>>j)&1 for j in range(n)) for d in range(N)]
    assert parity==[0]+[N//2]*(N-1)
    for origin in ('fresh','factory','shift'):
        marginal=Counter()
        mistakes=loss=one=0
        for u in range(N):
            for seed in range(N):
                x={'fresh':u,'factory':seed,'shift':u^1}[origin]
                marginal[x]+=1
                mistakes+=int(x!=u)
                loss+=parity[u^x]
                one+=bit[u^x]
        assert marginal==uniform
        m=Q(mistakes,N*N)
        assert m==2*Q(N-1,N)*Q(loss,N*N*(N-1))
        assert m<=n*Q(one,N*N*n)
        if origin=='shift':assert m==n*Q(one,N*N*n)
        assert 1-m=={'fresh':1,'factory':Q(1,N),'shift':0}[origin]
print("n=1..6, all three origins. Same marginal word law, distinct causes.")
print("Nonzero parity identity, coordinate inequality and sharpness passed.")
print("n=16 true agreement by formula: fresh 1, factory 1/65536, shift 0.")
