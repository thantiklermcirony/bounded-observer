"""Bounded-order reversible tape controls, clock and finite reflected rule."""
from itertools import product
from math import comb, cos, sin, pi, sqrt, exp, ceil
import numpy as np

def guard(n,r,s):
    # Explicit support for thermometer r->s, indices start at one.
    return sorted(x for x in (set(range(min(r,s)+1,max(r,s)+1)) | {r,r+1,s,s+1})
                  if 1<=x<=n)

def guard_check():
    tests=0
    for n in range(1,20):
        for r,s in product(range(n+1),repeat=2):
            if abs(s-r)>4:continue
            support=guard(n,r,s)
            assert len(support)<=8
            for x in range(n+1):
                assert all((i<=r)==(i<=x) for i in support)==(r==x)
                assert all((i<=s)==(i<=x) for i in support)==(s==x)
                tests+=1
    # Reversible three-digit clocks, all transitions in encoded rows.
    links=0
    for L in (1,5,20,75):
        J=6*L
        b=ceil((J+1)**(1/3))
        addr=[tuple(j//b**d%b for d in range(3)) for j in range(J+1)]
        assert len(set(addr))==J+1
        for j in range(J):
            assert max(addr[j])<b and max(addr[j+1])<b
            assert sum(1+(u!=v) for u,v in zip(addr[j],addr[j+1]))<=6
            links+=1
    print("Thermometer input and inverse guards",tests,"clock links",links)

def tree(M,Q,K,L):
    # Tuples are (tape_prefix, reserve, source remaining, stack).
    paths={((),M,Q,()):1}
    # Weights are kept as numerators over 4^i.
    marked=0
    for i in range(1,L+1):
        new={}
        for key,num in paths.items():
            t,r,s,h=key
            if len(t)<i-1 or r<3 or s==0 or len(h)==K:
                assert key not in new
                new[key]=num*4
                continue
            for x in (0,1):
                W=M+4-r
                rb=r-3
                sb=s-1
                assert rb+W+3==M+4
                j=3 if r==M else 4
                r1=rb+j*x
                h1=h+(i,) if x and r==M else h
                s1=sb+(1-x)
                assert r1+W+3-j*x==M+4
                assert s1+sum(t)+x==Q
                dst=(t+(x,),r1,s1,h1)
                assert dst not in new
                # Postguard determines exactly one parent.
                push=bool(h1 and h1[-1]==i)
                assert not push or (x and r1==M)
                pre_r=M if push else r1+3-4*x
                assert (dst[0][:-1],pre_r,s1+x,h1[:-1] if push else h1)==key
                assert push or not h1 or h1[-1]<i
                marked+=push
                new[dst]=num*(3 if x else 1)
        paths=new
        assert sum(paths.values())==4**i
    assert sum(sum(t)*n for (t,r,s,h),n in paths.items())*4==3*sum(
        len(t)*n for (t,r,s,h),n in paths.items())
    assert sum(len(h)*n for (t,r,s,h),n in paths.items())==sum(
        (M-r)*n for (t,r,s,h),n in paths.items())
    return len(paths),marked

def cursor():
    # Exact compressed trajectory with one charged write at every third step.
    # Branch-resolved cursor positions carry the full reachable prefix basis.
    L=3;J=6*L
    levels=[list(product((0,1),repeat=min(j//3,L))) for j in range(J+1)]
    at={(j,v):i for i,(j,v) in enumerate(( (j,x) for j,lev in enumerate(levels) for x in lev ))}
    H=np.zeros((len(at),)*2)
    for j in range(1,J+1):
        w=pi/(2*J)*sqrt(j*(J+1-j))
        for x in levels[j]:
            if j%3==0 and j<=3*L:
                parent=x[:-1];coupling=sqrt(.75 if x[-1] else .25)
            else:parent=x;coupling=1.
            a,b=at[j,x],at[j-1,parent]
            H[a,b]=H[b,a]=w*coupling
    val,V=np.linalg.eigh(H)
    assert abs(max(abs(val))-pi/2)<1e-11
    for u in (0,.1,.5,.75,.88,1.):
        out=(V*np.exp(-1j*J*u*val))@V[0,:]
        p=sin(pi*u/2)**2
        for j,lev in enumerate(levels):
            weight=comb(J,j)*p**j*(1-p)**(J-j)
            for x in lev:
                ref=weight*.75**sum(x)*.25**(len(x)-sum(x))
                assert abs(abs(out[at[j,x]])**2-ref)<1e-11
        if u>=.75:
            assert sum(abs(out[i])**2 for (j,_),i in at.items() if j<J//2)<=exp(-J/4)+1e-12
    print("Branch-resolved cursor basis",len(at),"tested times",6)

def cutoff(M):
    L=M*M//3
    # Use a tighter sample cap than in proof so overflow tails are visible.
    K=M
    full=np.zeros(M-2);full[0]=1.
    cap=np.zeros((K,M-2));cap[0,0]=1.
    T=U=overflow=prob=0.
    for _ in range(L):
        T+=full.sum()
        U+=cap.sum()
        overflow+=.75*full[0]
        prob+=.75*cap[-1,0]
        f=np.zeros_like(full);c=np.zeros_like(cap)
        f[0]=.75*full[0];f[:-1]+=.75*full[1:];f[3:]+=.25*full[:-3]
        c[1:,0]=.75*cap[:-1,0];c[:,:-1]+=.75*cap[:,1:];c[:,3:]+=.25*cap[:,:-3]
        full=f;cap=c
    assert overflow<=M+1e-10 and prob<=overflow/K+1e-10
    assert -1e-10<=T-U<=prob*L+1e-10
    print(M,*(f"{x:.6f}" for x in [T/M**2,U/M**2,overflow/M,prob]))

if __name__=="__main__":
    guard_check()
    sizes=[tree(*p) for p in product((3,6,9),(1,5,10),(1,3,8),(5,9))]
    print("Finite trees",len(sizes),"terminal histories",sum(x[0] for x in sizes),
          "marked links",sum(x[1] for x in sizes))
    # Losing the overflow guard creates a direct collision.
    M=8
    assert min(M,M-1+1)==min(M,M+1)
    cursor()
    print("M  full/M^2  capped/M^2  E[spills]/M  P(cap reached)  (K=M)")
    for M in (9,18,36,72):cutoff(M)
    print("PASS")
