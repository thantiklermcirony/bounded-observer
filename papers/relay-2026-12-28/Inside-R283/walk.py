"""Exact minimum variation for a finite energy reference.
K is the restricted transition matrix of a symmetric binomial step.
Integer elimination and Fraction back substitution. LP is a separate cross-check.
"""
from fractions import Fraction as F
from math import comb
from functools import lru_cache
import numpy as np

def weights(n):
    assert n>=1
    return [comb(2*n,i) for i in range(2*n+1)]

def band(n,d):
    w=weights(n)
    return w[n+d] if abs(d)<=n else 0

def solve(a,b):
    m=len(a)
    t=[x+y for x,y in zip(a,b)]
    prev=1
    for i in range(m):
        z=t[i][i]
        assert z>0
        for j in range(i+1,m):
            for k in range(i+1,len(t[j])):
                u=z*t[j][k]-t[j][i]*t[i][k]
                assert u%prev==0
                t[j][k]=u//prev
            t[j][i]=0
        prev=z
    g=[[F(0)]*len(b[0]) for _ in a]
    for i in reversed(range(m)):
        for k in range(len(b[0])):
            g[i][k]=(F(t[i][m+k])-sum(t[i][j]*g[j][k] for j in range(i+1,m)))/t[i][i]
    return list(zip(*g))

def expand(q,n):
    return [sum((F(band(n,i-j-n),4**n)*v for j,v in enumerate(q)),F(0))
            for i in range(len(q)+2*n)]

@lru_cache(None)
def best(L,n):
    m=L-2*n
    assert m>=1
    c=(m-1)//2
    d=4**n
    a=[[d*(i==j)-band(n,i-j) for j in range(m)] for i in range(m)]
    h,g=solve(a,[[d,d*int(i==c)] for i in range(m)])
    assert all(t>0 for t in g) and sum(g)==h[c]==max(h)
    assert h==h[::-1] and all(h[j]<h[j+1] for j in range(c))
    for i,row in enumerate(a):
        assert sum(k*t for k,t in zip(row,h))==d
        assert sum(k*t for k,t in zip(row,g))==d*int(i==c)
    r=[t/h[c] for t in g]
    p=expand(r,n)
    q=[F(0)]*n+r+[F(0)]*n
    cost=1/h[c]
    assert sum(q)==sum(p)==1 and sum(abs(x-y) for x,y in zip(q,p))==2*cost
    assert [i for i,(x,y) in enumerate(zip(q,p)) if x>y]==[c+n]
    assert sum((x-y)*i for i,(x,y) in enumerate(zip(p,q)))==0
    assert sum((x-y)*i*i for i,(x,y) in enumerate(zip(p,q)))==F(n,2)
    assert cost>=F(n,2*((L-1)**2//4))
    if n==1:assert cost==F(1,2*((L-1)**2//4))
    if m==1:assert cost==1-F(comb(2*n,n),4**n)
    return cost,p,q,h

def numeric(L,n):
    return np.array([[band(n,i-j-n)/4**n for j in range(L-2*n)] for i in range(L)])

def lp(L,n):
    from scipy.optimize import linprog
    k=numeric(L,n)
    m=L-2*n
    a=np.eye(L,m,k=-n)-k
    sol=linprog(np.r_[np.zeros(m),np.ones(L)*.5],
          A_ub=np.block([[a,-np.eye(L)],[-a,-np.eye(L)]]), b_ub=np.zeros(2*L),
          A_eq=np.r_[np.ones(m),np.zeros(L)][None],b_eq=[1])
    assert sol.success
    return sol.fun

def sector(L,n):
    # Apply the individual isometries to a coherent superposition. Keep all
    # 4**n histories, with separate 01 and 10 rows and a nontrivial phase.
    _,p,q,_=best(L,n)
    cur=q[n:L-n]
    levels=[cur]
    for _ in range(n):
        cur=expand(cur,1)
        levels.append(cur)
    assert levels[-1]==p
    state=np.sqrt(np.array(p,float))[None,:].astype(complex)
    steps=np.array([-1,0,0,1])
    phases=np.exp(0.37j*(steps+1))
    ideal=np.ones(1,complex)
    for r in range(n,0,-1):
        pad=n-r
        old=[F(0)]*pad+levels[r]+[F(0)]*pad
        new=[F(0)]*(pad+1)+levels[r-1]+[F(0)]*(pad+1)
        u=np.zeros((4*L,L),complex)
        for j,w in enumerate(old):
            if w:
                for b,s in enumerate(steps):
                    k=j-s
                    if 0<=k<L:
                        u[b*L+k,j]=phases[b]*np.sqrt(float(new[k]/(4*w)))
        assert np.max(abs(u.conj().T@u-np.diag([int(t>0) for t in old])))<2e-14
        assert np.all((np.repeat(steps,L)+np.tile(np.arange(L),4))[:,None]*u==u*np.arange(L))
        state=(state@u.T).reshape(-1,L)
        ideal=np.kron(ideal,phases/2)
        assert np.max(abs(state-ideal[:,None]*np.sqrt(np.array(new,float))))<2e-14

if __name__=='__main__':
    count=0
    for L in range(3,30):
        for n in range(1,(L+1)//2):
            c,*_=best(L,n)
            assert abs(float(c)-lp(L,n))<3e-9
            count+=1
    for n in range(1,7):
        for m in [1,2,7,14]:
            sector(2*n+m,n)
    print(count,'exact lifetime and occupation certificates with independent linear programs')
    print('24 sequential isometries through six outputs. All sector and product tests passed.')
    print('levels outputs spare min_TV lifetime')
    for L,n in [(3,1),(5,1),(5,2),(9,2),(11,1),(11,3),(11,5),(21,5),(41,10),(41,20)]:
        c,p,q,h=best(L,n)
        print(L,n,L-2*n,str(c) if L<=11 else f'{float(c):.9f}',f'{float(1/c):.8f}')
