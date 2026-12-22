"""Exchangeability tests. First coordinate is a rational turn modulo one.
Remaining integer coordinates refer to independent classes modulo rational turns."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import lcm, comb, sqrt
import numpy as np
from multiplicity import matrix_case,row

def add(a,b):
    return ((a[0]+b[0])%1,)+tuple(x+y for x,y in zip(a[1:],b[1:]))

def mul(n,a):
    return ((a[0]*n)%1,)+tuple(n*v for v in a[1:])

def rank(vs):
    vectors=[list(map(Q,v)) for v in vs]
    if not vectors:return 0
    for i in range(len(vectors[0])):
        if any(v[i] for v in vectors):
            p=next(v for v in vectors if v[i])
            return 1+rank([[x-y*v[i]/p[i] for x,y in zip(v,p)] for v in vectors if v is not p])
    return 0

def exterior(A,k):
    B=Counter()
    for I in combinations(range(len(A)),k):
        y=mul(0,A[0])
        for i in I:y=add(y,A[i])
        B[y]+=1
    return B

def highest(B):
    t=max(a[1:] for a in B)
    return Counter({a:m for a,m in B.items() if a[1:]==t})

def examples(A):
    A=sorted(A,key=lambda x:x[1:],reverse=True)
    d=len(A);full=exterior(A,d)
    g=next(iter(full));assert full[g]==1
    r=rank([add(x,mul(-1,A[0]))[1:] for x in A])
    basis=[];sizes=[];prefix=[]
    for k in range(1,d):
        if A[k][1:]==A[k-1][1:]:continue
        H=highest(exterior(A,k))
        assert sum(H.values())==1
        p=next(iter(H));v=add(mul(d,p),mul(-k,g))[1:]
        if rank(basis+[v])>len(basis):
            basis.append(v);sizes.append(k);prefix.append(p)
    assert len(basis)==r
    L=lcm(d,*sizes)
    steps=[add(mul(L//k,v),mul(-L//d,g)) for k,v in zip(sizes,prefix)]
    assert rank([v[1:] for v in steps])==r
    count=0
    for N in range(1,8*L+1):
        m=N//L;u=N%d
        rest=Counter({mul(0,g):1})
        for j in range(u):
            B=Counter()
            for a,c in rest.items():
                for b in A:B[add(a,b)]+=c
            rest=highest(B)
        selected=mul(u,A[0]);b=rest[selected]
        assert 1<=b<=d**u
        seen=set()
        for assignment in product(range(m+1),repeat=r):
            if sum(assignment)>m:continue
            phase=mul((N-u)//d,g)
            for step,n in zip(steps,assignment):phase=add(phase,mul(n,step))
            phase=add(phase,selected)
            assert phase[1:] not in seen
            seen.add(phase[1:])
            count+=1
        assert len(seen)==comb(m+r,r)
    print('d',d,'rank',r,'prefixes',sizes,'L',L,'assignments',count)
    return count

def direct():
    # Return polynomial for the two different strings 01,10. Both are in one phase.
    A,p,a,L=matrix_case((1,1),[0.,sqrt(2)-1],1)
    X=np.array([[0.,1.],[1.,0.]])
    defect=max(np.linalg.norm(B@X-X@B) for B in A)
    assert defect>1e-8
    print('Order three, two copies. Largest swap commutator of a coefficient %.12f.'%defect)
    # A separate bit implementation gives a scalar amplitude on every full phase.
    for h in (1,2,3):
        for x in (sqrt(2)-1,sqrt(3)-1):
            for N in (1,2,5,16,63,128):
                K=N.bit_length()
                turn=[(2**j*x+.5)%1-.5 for j in range(K)]
                T={0:np.ones(1)}
                for j,g in enumerate(turn):
                    w=np.array(row(h,Q(g)),float)
                    T={n+(bit<<j):np.convolve(t,w if bit==0 else w[::-1])
                       for n,t in T.items() for bit in (0,1)}
                ref=T[0];xgrid=np.arange(len(ref));scale=(h+.5)*K
                R=np.correlate(ref,ref,'full')
                span=[]
                for i in range(N+1):
                    a=sum(t*((i>>j)&1) for j,t in enumerate(turn));span.append(a)
                    assert abs(a-i*x-round(a-i*x))<1e-11
                    assert np.max(np.abs(np.correlate(T[i],T[i],'full')-R))<1e-12
                    for k in range(2*h+1):
                        assert abs(T[i]@(((xgrid+a)/scale)**k)-ref@((xgrid/scale)**k))<1e-12
                assert np.ptp(span)+h*K<=scale
    print('36 independent binary constructions verified to 128 copies, through order seven.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    z=Q(0)
    xs=[[(z,0),(z,1)],[(z,1)]*2+[(z,0)]*2,
        [(z,0,0),(z,0,1),(z,1,0)],[(z,1),(Q(1,2),1),(z,0),(z,0),(z,-1)],
        [(z,0,0),(z,1,0),(z,0,1),(z,1,1),(Q(1,3),1,1)],
        [(z,0),(Q(1,3),0),(Q(2,3),0)]]
    print('Checked total assignments',sum(examples(A) for A in xs))
    direct()
