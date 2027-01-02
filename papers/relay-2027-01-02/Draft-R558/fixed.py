"""Independent check of the fixed ring in Study.md."""
if not __debug__:
    raise RuntimeError("Enable assertions.")
from itertools import combinations
from math import factorial
L, N, D = 35, 160, 64
sites = list(combinations(range(L),2))
index = dict(zip(sites,range(len(sites))))
adj = [i for i,(x,y) in enumerate(sites) if y-x in (1,L-1)]
B = [[index[tuple(sorted((r,(s+e)%L)))] for r,s in ((x,y),(y,x))
      for e in (-1,1) if (s+e)%L != r] for x,y in sites]
v = [1]+[0]*(len(sites)-1)
F = factorial(N)*D**N
coeff = []
for n in range(1,N+1):
    v = [sum(v[k] for k in row) for row in B]
    if n%2:
        w = (-1)**(n//2)*F//(factorial(n)*D**n)
        coeff.append([w*v[k] for k in adj])
assert 10**12*44**(N+1) < factorial(N+1)
for j in range(9*D,11*D+1):
    a = [0]*L
    for c in reversed(coeff):
        a = [x*j*j+y for x,y in zip(a,c)]
    S = j*j*sum(x*x for x in a)
    assert 10000*S > 821*F*F
    if j==10*D:
        assert 11939767*F*F < 10**8*S < 11939769*F*F

print("Fixed 35-ring contact bound passed on all 129 nodes")
