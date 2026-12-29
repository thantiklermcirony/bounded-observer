"""Local.md. Integer tetrahedral counts and exact Fraction identities."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from random import Random

rng=Random(40517)


def check(tets):
    incidence=Counter(e for t in tets for e in combinations(sorted(t),2))
    d,s,R,L=Counter(),Counter(),Counter(),Counter()
    for e,n in incidence.items():
        for v in e:
            d[v]+=1
            s[v]+=n
            L[v]+=(n-5)*(n-6)
    B,E=len(d),len(incidence)
    assert all(s[v]==6*d[v]-12 for v in d)
    minus=plus=0
    for (v,w),n in incidence.items():
        term=F(n*n,s[v]*s[w])
        R[v]+=term
        R[w]+=term
        minus+=n*n*(F(1,s[v])-F(1,s[w]))**2
        plus+=term*(s[v]-s[w])**2
    assert sum(R.values())+minus==sum(F(36*d[v]-132+L[v],s[v]**2) for v in d)
    weighted=sum(s[v]**2*R[v]-(36*d[v]-132) for v in d)
    assert weighted==sum(L.values())+plus
    edge=sum((n-5)**2 for n in incidence.values())
    assert 2*edge==2*(E-6*B)+sum(L.values())
    K,J,goal=F(1356,1000),F(306,1000),F(29,2)
    target=goal-J/(4*K)
    shifted=K*sum((x-target)**2 for x in d.values())+J*F(sum(L.values()),2)
    assert K*sum((x-goal)**2 for x in d.values())+J*edge==shifted+B*(K*(goal**2-target**2)-6*J)
    assert (plus==0)==(len(set(d.values()))==1)
    return B,E,weighted,plus


if __name__=="__main__":
    # Each stellar subdivision preserves the boundary triangulation type.
    tets=list(combinations(range(5),4))
    for j in range(101):
        B,E,total,extra=check(tets)
        if j in (0,1,10,100):
            print(f"B={B}, E={E}, weighted residual={float(total):.6f}, neighbour term={float(extra):.6f}")
        t=tets.pop(rng.randrange(len(tets)))
        tets.extend(u+(B,) for u in combinations(t,3))
    for p in range(4,33):
        q=64-p
        check([(i,(i+1)%p,p+j,p+(j+1)%q) for i in range(p) for j in range(q)])
    print("101 triangulations from the simplex boundary and 29 cycle joins passed. Exact rational comparisons.")
