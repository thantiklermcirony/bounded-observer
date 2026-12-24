"""Cost of a simultaneous return. Exact positive integer weights until printing."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb

def join(P,Q0):
    out=Counter()
    for i,p in P.items():
        for j,q in Q0.items():out[i+j]+=p*q
    return out
def powers(P,n):
    q={0:1}
    for _ in range(n):q=join(q,P)
    return q
def count(P,confidence=Q(99,100)):
    c=0
    for d,u in enumerate(sorted(P.values(),reverse=True),1):
        c+=u
        if c>=confidence*sum(P.values()):return d
def best(P,S):
    return max(sum(P.get(s-b,0) for s in S) for e in P for b in [min(S)-e]+[s-e for s in S])
for n in (1,4,16,64,256):
    q1=powers({0:1,1:1,2:1},n)
    b=n+1
    q2=powers({0:1,1:1,b:1},n)
    assert len(q1)==2*n+1 and len(q2)==comb(n+2,2)
    print(f'N={n:3d}   progression {len(q1):4d} exact {count(q1):4d} at 99%   two independent gaps {len(q2):5d} exact {count(q2):4d} at 99%')
cases=0
for base in ({0:5,1:2,4:3},{0:1,1:7,2:4},{0:3,2:5,3:6}):
    P=powers(base,2)
    for d in range(1,len(P)+1):
        est=max(best(P,s) for s in combinations(sorted(P),d))
        assert est==sum(sorted(P.values(),reverse=True)[:d])
        cases+=1
print(cases,'exact placement optima agree with sorted masses.')
