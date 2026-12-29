"""Certificate for the single-link experiment. Only integers and rationals."""
from fractions import Fraction as F
from math import factorial
from itertools import product
N = 200
# A = Z tensor I. B = X tensor (X+Z) for the independent axes,
# or (X-Z) tensor I for the other model. The port coupling is 2.
def high(orth,v):
    a,b,c,d = v
    return [c+d,c-d,a+b,a-b] if orth else [c-a,d-b,a+c,b+d]


def step(orth,v):
    x,y = v[:4],v[4:]
    return [s*a+2*b for a,b,s in zip(x,y,[1,1,-1,-1])]+[2*a+b for a,b in zip(x,high(orth,y))]


def amplitude(orth,i):
    v = [int(j==i) for j in range(8)]
    a,b = [0]*4,[0]*4
    for l in range(N+1):
        c = a if l%2==0 else b
        f = (1 if l%4==0 or l%4==3 else -1)
        f *= 1359**l*100**(N-l)*(factorial(N)//factorial(l))
        for j in range(4):
            c[j] += f*v[4+j]
        v = step(orth,v)
    return a,b


D = 100**N*factorial(N)
tail = F(7*1359,200)**(N+1)/factorial(N+1)
assert tail < F(1,10**30)
pad = F(2,100)+tail*(2+tail)
for orth in (True,False):
    col = [amplitude(orth,i) for i in range(4)]
    for i,j in product(range(4),repeat=2):
        a,b = col[i]
        c,d = col[j]
        r = sum(x*y for x,y in zip(a+b,c+d))
        im = sum(x*y-z*w for x,y,z,w in zip(a,d,b,c))
        if i==j==0:
            prob = F(r,D**2)
        assert not im and F(r,D**2)==(prob if i==j else 0)
    assert prob-pad > F(93,100) if orth else prob+pad < F(7,100)
    print("four" if orth else "two","directions, central transfer %.8f"%prob)
    print("outward bounds %.5f to %.5f"%(((prob-pad)*100000//1/100000),(-(-(prob+pad)*100000//1)/100000)))
assert 10*F(7,100)**3 < F(1,250)
print("Time in [13.58, 13.60], Taylor order 200, norm tail < 1e-30.")
print("Five launches, majority vote. Either error <= 0.00343.")
