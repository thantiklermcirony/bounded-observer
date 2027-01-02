"""Check route selection and support from complex matrix entries indexed by XOR."""
import numpy as np
from itertools import combinations
from collections import deque
from math import sqrt
from functools import lru_cache

def routes(trans,order):
    n=len(order);N=1<<n
    assert all(np.allclose(a,np.conjugate(a[np.arange(N)^r])) for r,a in trans.items())
    moves=[[(s^r,-1j*a[s]/abs(a[s])) for r,a in trans.items() if a[s]!=0] for s in range(N)]
    @lru_cache(None)
    def search(s):
        todo={s^(1<<i) for i in order}
        q=deque([s]);info={s:(0,1)}
        while q and todo:
            x=q.popleft()
            d,u=info[x]
            for v,w in moves[x]:
                if v not in info:
                    info[v]=d+1,u*w
                    todo.discard(v);q.append(v)
        assert not todo
        return {y:info[y] for y in (s^(1<<i) for i in order)}
    longest=max(d for s in range(N) for d,_ in search(s).values())
    g=np.ones(N,complex)
    for s in range(1,N):
        p=0
        for i in order:
            if s>>i&1:
                g[s]*=search(p)[p^(1<<i)][1];p^=1<<i
    return longest,g

def walsh(a):
    a=a.copy();w=1
    while w<len(a):
        m=a.reshape(-1,2*w);l=m[:,:w].copy();r=m[:,w:].copy()
        m[:,:w]=l+r;m[:,w:]=l-r
        w*=2
    return a/len(a)
def support(trans,n):
    G=set()
    for t,a in trans.items():
        for mask in np.where(abs(walsh(a))>1.e-9)[0]:
            G.update(combinations([i for i in range(n) if (int(mask)|t)>>i&1],2))
    return G
def change(trans,g):
    x=np.arange(len(g))
    return {r:a*g*g[x^r].conjugate() for r,a in trans.items()}
def distances(G,n):
    d=np.full((n,n),100000)
    np.fill_diagonal(d,0)
    for i,j in G:d[i,j]=d[j,i]=1
    for k in range(n):d=np.minimum(d,d[:,k,None]+d[k,None,:])
    return d

def sharp(L):
    n=2*L+1;k=n-1
    v=np.arange(1<<n);u=np.ones(len(v),complex)
    z=lambda i:1-2*((v>>i)&1)
    # Half path. The additional bridge preserves the enabling condition.
    if L==1:trans={2:z(0)+1j*z(1)*z(k)}
    else:
        trans={2:u*(1+z(0))/2,1<<(k-1):u*z(k)}
        for i in range(k-1):trans[3<<i]=u
    trans[1]=u;trans[1<<k]=u
    assert support(trans,n)=={(i,i+1) for i in range(k)}
    length,g=routes(trans,[0,k]+list(range(1,k)))
    assert length==L
    # Bridge coefficient factors exactly over the two identical halves.
    B=g*g[v^(1<<k)].conjugate()
    assert np.max(abs(B-B[v^1]))>1.9
    coeff=walsh(B)
    ids=np.where(abs(coeff[1::2])>1.e-9)[0]
    assert len(ids)>0
    print('L',L,'half configurations',len(v),'terms reaching both far bits',len(ids)**2,'distance',4*L+1)

def unavoidable(L):
    n=2*L;x=np.arange(1<<n)
    a=(1<<L)-1;b=a<<L
    u=np.ones(len(x),complex)
    z=lambda r:np.array([(-1)**(int(v)&r).bit_count() for v in x])
    trans={1:z(b).astype(complex),1<<L:u}
    for i in range(L-1):
        trans[3<<i]=u;trans[3<<(i+L)]=u
    other=change(trans,1-2*((1-z(a))//2)*((1-z(b))//2))
    assert np.allclose(other[1],1) and np.allclose(other[1<<L],z(a))
    p=distances(support(trans,n),n);q=distances(support(other,n),n)
    assert min(p[L-1,L:])==L and min(q[2*L-1,:L])==L
    def action(masks):
        a=u.copy();r=0
        for m in masks:a*=other[m][x^r];r^=m
        return r,a
    r,U=action([1]+[3<<i for i in range(L-1)])
    s,V=action([1<<L]+[3<<(i+L) for i in range(L-1)])
    assert np.allclose(U[x^s]*V,-V[x^r]*U)
    if L<=3:assert routes(trans,list(range(n)))[0]==L

def main():
    for L in range(1,5):sharp(L)
    for L in range(1,7):unavoidable(L)
    print('all-rule obstruction through L=6, exact opposite-arm anticommutation')
    rng=np.random.default_rng(588)
    count=0
    for n in range(2,7):
        x=np.arange(1<<n)
        for it in range(15):
            masks=[1]+[3<<j for j in range(n-1)]
            if it%2==0:masks+=list({1<<j for j in range(n)}-set(masks))
            trans={}
            for r in masks:
                a=rng.normal(size=len(x))+1j*rng.normal(size=len(x))
                trans[r]=a+a[x^r].conjugate()
            order=rng.permutation(n).tolist()
            L,g=routes(trans,order)
            h=np.exp(1j*rng.normal(size=len(x)))
            alt=change(trans,h)
            assert np.allclose(routes(alt,order)[1],h[0]*g/h)
            assert np.allclose(routes({t:-a.conjugate() for t,a in trans.items()},order)[1],g.conjugate())
            count+=1
    print('phase and reflection checks',count)
if __name__=='__main__':main()
