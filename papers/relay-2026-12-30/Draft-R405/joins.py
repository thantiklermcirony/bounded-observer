"""Joins.md. Independent incidence and spectral checks, synthetic only."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
import numpy as np


def check(p,q):
    B=p+q
    E=Counter()
    for i in range(p):
        for j in range(q):
            tet=(i,(i+1)%p,p+j,p+(j+1)%q)
            E.update(combinations(sorted(tet),2))
    assert len(E)==B+p*q
    s=Counter()
    for (u,v),w in E.items():
        s[u]+=w
        s[v]+=w
    P=np.zeros((B,B))
    R=[F(0)]*B
    for (u,v),w in E.items():
        c=F(w*w,s[u]*s[v])
        R[u]+=c
        R[v]+=c
        P[u,v]=P[v,u]=np.sqrt(float(c))
    for j in range(B):
        assert R[j]==F(1,18)+F(4,9*(p if j<p else q))
    mu=sum(R)/B
    assert mu==F(1,18)+F(8,9*B)
    var=sum((v-mu)**2 for v in R)/B
    assert var==F(16*(p-q)**2,81*B*B*p*q)
    spec=[1.,-1./3]+[np.cos(2*np.pi*j/n)/3 for n in (p,q) for j in range(1,n)]
    np.testing.assert_allclose(np.linalg.eigvalsh(P),sorted(spec),rtol=0,atol=1e-12)
    return mu,max(R),var


if __name__=="__main__":
    for B in range(8,49):
        rows=[check(p,B-p) for p in range(4,B//2+1)]
        assert len(set(row[0] for row in rows))==1
        assert min(rows,key=lambda r:r[1])==rows[-1]
    print("All splits up to 48 vertices passed exact return and variance checks, spectra matched.")
    for p in (4,6,16,32):
        mu,peak,var=check(p,64-p)
        print(f"p={p:2d}, q={64-p:2d}, mean={mu}, peak={peak}, variance={var}")
    for B in (64,125,216):
        mu,peak,_=check(6,B-6)
        assert mu<F(2,27)<peak
        assert 2*(B+6*(B-6))==14*B-72
    print("Mean and worst-site ordering reverse against periodic sheets at 64, 125, 216 sites.")
    assert F(372,72**2)==F(31,432)<F(2,27)<F(1,13)
    print("Degree-14 lower bound 31/432. Existence at equality left open.")
