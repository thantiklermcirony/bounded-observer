"""R38. Exact common moments for any finite rational phase set. No third-party imports."""
from fractions import Fraction as Q
from math import factorial,comb,prod
from itertools import combinations
from collections import Counter

def alphabet(xs):
    P=sorted(set(Q(x)%1 for x in xs))
    if not P:raise ValueError("Empty phase set")
    return P

def windows(P,n):
    P=alphabet(P)
    M=len(P)
    assert n>=1
    for s in range(M):
        grid=[P[j%M]+j//M for j in range(s,s+n*(M-1)+1)]
        yield grid[-1]-grid[0],grid

def cost(P,n):
    return min(w for w,_ in windows(P,n))

def by_gaps(P,n):
    P=alphabet(P); M=len(P)
    q,r=divmod(n,M)
    two=P+[x+1 for x in P]
    return n-q-max(two[i+r]-two[i] for i in range(M))

def data(grid,n):
    P=alphabet(grid)
    G={a:[x for x in grid if x%1==a] for a in P}
    holes=[v[0]-j for v in G.values() for j in range(n-len(v))]
    assert len(set(holes))==len(holes)==n-1
    return G,holes

def build(grid,n):
    G,Z=data(grid,n)
    answers={}
    for a,sites in G.items():
        b=n-len(sites);x=sites[0]
        h=[Q(factorial(b))]
        for r in Z:
            if r%1==a:continue
            beta=x+1-r
            assert 0<beta<b+1
            # k factors have already been included. Degree k-b.
            k=len(h)+b-1
            h=[(i+beta)*(h[i] if i<len(h) else 0)
               +(k+2-i-beta)*(h[i-1] if i else 0) for i in range(len(h)+1)]
        scale=factorial(n-1)
        assert len(h)==len(sites) and min(h)>0 and sum(h)==scale
        ans=dict(zip(sites,[q/scale for q in h]))
        answers[a]=ans
    return answers

def verify(D,n):
    common=None
    for a,d in D.items():
        assert all(x%1==a for x in d)
        mm=[sum(t**j*w for t,w in d.items()) for j in range(n+1)]
        if common is None:common=mm
        assert mm[0]==1 and mm[:n]==common[:n]
    if len(D)>1:
        assert len(set(sum(t**n*w for t,w in d.items()) for d in D.values()))>1
    return common[:n]

def best(P,n):
    w,g=min(windows(P,n))
    ans=build(g,n)
    verify(ans,n)
    return w,ans

def half(a,d):
    return sum(q*(-1 if int(x-a)%2 else 1) for x,q in d.items())

def report():
    for n in (1,2,3,4,5,6,7,8,9):
        cases=0
        for k in range(1,8):
            for rest in combinations(range(1,7),k-1):
                p=[Q(x,7) for x in (0,)+rest]
                assert cost(p,n)==by_gaps(p,n)
                for w,g in windows(p,n):
                    D=build(g,n)
                    verify(D,n)
                    cases+=1
        print('order',n,'sets 64, tested windows',cases)
    for m in range(2,9):
        P=[Q(j,m) for j in range(m)]
        for n in range(1,8):
            w,D=best(P,n)
            assert w==Q(n*(m-1),m)
            dist=[1]
            for _ in range(n):
                dist=[sum(dist[j] for j in range(len(dist)) if 0<=i-j<m)
                      for i in range(len(dist)+m-1)]
            for d in D.values():
                for x,p in d.items():assert p==Q(dist[int(x*m)],m**(n-1))
    print('Uniform controls. 49 convolution laws recovered.')
    P=[Q(i,7) for i in (0,1,3)]
    S={Q(0)}
    for k in range(1,5):
        S={(s+t)%1 for s in S for t in P}
        w,D=best(S,5)
        print(k,'copies. Numerators',sorted(int(7*x) for x in S),'width',w,'nodes',sum(map(len,D.values())))
        if k==1:
            print('Shared moments',*[str(v) for v in verify(D,5)])
            for a,d in D.items():
                print('phase',a,'weights',*[str(p) for p in d.values()])
                print('  signed half amplitude',half(a,d),'probability',half(a,d)**2,'average return',sum(q*q for q in d.values()))
    print('All exact checks passed.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    report()
