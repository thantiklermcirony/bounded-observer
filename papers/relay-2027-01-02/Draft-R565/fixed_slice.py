"""Integer and rational sign certificates for the periodic five-door symbol.
All inequalities use exact comparisons. Decimal output is for readability only.
"""
from itertools import permutations
from functools import lru_cache
from fractions import Fraction as Q
from math import factorial,isqrt
from collections import Counter

origin = (0,)*5
X = (1, 0, 0, 0, -1)
Y = (1, 1, 0, -1, -1)
orbits = [set(permutations(v)) for v in (X,Y)]
def canon(v):
    a = tuple(sorted(v))
    return min(a, tuple(-i for i in a[::-1]))
@lru_cache(None)
def nn(v,orbit):
    return list(Counter(canon(tuple(a+b for a,b in zip(v,k))) for k in orbits[orbit]).items())

def node(j,targets):
    # s approximates 1-cos(pi*j/16) to within 1e-6.
    # 3.1415926 < pi < 3.1415927, and 4**26 / 26! < 1e-9.
    t = Q(314159265*j,1600000000)
    assert t<4 and 4**26*10**9 < factorial(26)
    d = 10**6
    p = round(d*sum((-1)**(k+1)*t**(2*k)/factorial(2*k) for k in range(1,13)))
    assert 0<=p<=2*d
    # Integer-scaled F.
    C = 7561*d*d + 7768*p*d + 1616*p*p
    a = 510*d*d + 312*p*d + 64*p*p
    b = 100*d*d
    low = isqrt(C-20*a+30*b)
    high = isqrt(C+5*a+30*b)+1
    L = high*high-low*low
    g0 = high*high+low*low-2*C
    r = Q(high-low,high+low)
    n = 1
    while 2*r**(n+1) > Q(1,9000)*(n+1)*(1-r):
        n+=1
    @lru_cache(None)
    def val(k,v):
        # [z^v] L^k T_k((high^2+low^2-2*scaled F)/L)
        if k == 0:
            return int(v == origin)
        if max(-v[0],v[-1]) > k:
            return 0
        z = g0*val(k-1,v)
        for i,w in enumerate([2*a,-2*b]):
            z += w*sum(mult*val(k-1,u) for u,mult in nn(v,i))
        return z if k == 1 else 2*z-L*L*val(k-2,v)
    A = [sum(2*r**k*val(k,canon(v))/(k*L**k) for k in range(1,n+1)) for v in targets]
    err = 2*r**(n+1)/((n+1)*(1-r)) + Q(5,10**6)
    print(j,n,*(round(float(x),9) for x in A),round(float(err),9),flush=True)
    val.cache_clear()
    return A,err

if __name__=='__main__':
    # Bound trapezoidal aliasing using exp(12.8) > 350000.
    assert sum(Q(64,5)**k/factorial(k) for k in range(45)) > 350000
    targets = [X,Y,(2,0,0,0,-2),(2,0,0,-1,-1)]
    rows = [node(j,targets) for j in range(17)]
    assert rows[0][0][1]+rows[0][1] < -Q(1,1000)
    for i,v in enumerate(targets):
        avg = sum(w*A[i] for w,(A,e) in zip([1]+[2]*15+[1],rows))/32
        err = sum(w*e for w,(A,e) in zip([1]+[2]*15+[1],rows))/32 + Q(20,349999)
        print(v,'g interval',float(-2*(avg+err)),float(-2*(avg-err)))
        assert avg-err > Q(1,1000)

