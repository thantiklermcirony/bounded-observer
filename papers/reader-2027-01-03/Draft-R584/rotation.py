"""Rotating label construction and separate support/flip checks. No device calls."""
from math import asin, cos, exp, lgamma, log, log1p, pi, sin, sqrt
from fractions import Fraction
from functools import lru_cache
import numpy as np
from consensus import matching, fibers, scalar

@lru_cache(None)
def maps(d):
    pairs=[matching(v) for v in fibers(d)[:d//2+1]]
    forward={a:b for p in pairs for a,b in p.items()}
    return forward, {v:k for k,v in forward.items()}

def build(n,t,q):
    # Small models need t>=2 to have any paired tags.
    d=n-t
    blocks=n//t
    mask=(1<<t)-1
    switch={}
    for v in fibers(t):
        for a,b in zip(v[::2],v[1::2]):
            switch[a]=(b,0)
            switch[b]=(a,1)
    perms=maps(d)
    S=[]
    for x in range(2**n):
        j=x.bit_count()
        start=t*(j%blocks)
        tag=(x>>start)&mask
        low=(1<<start)-1
        data=(x&low)|((x>>(start+t))<<start)
        if tag not in switch or data.bit_count()>d//2 or j>n*q+n**.75:
            S.append(x)
            continue
        newtag,way=switch[tag]
        z=perms[way][data]
        a=(z&low)|(newtag<<start)|((z>>start)<<(start+t))
        assert a!=x and a.bit_count()==j and not x&a&~(mask<<start)
        assert (a^x).bit_count()<=2*(q*n+n**.75)
        S.append(a)
    assert all(S[y]==x for x,y in enumerate(S))
    return S

def exhaustive():
    cases=ports=0
    for n in range(5,14):
        for t in range(2,min(n-2,5)+1):
            for q in (.2,1/3,.47):
                m=2
                L=8
                y=pi-asin(2*m/L)
                f=sin(y/2)**2
                S=build(n,t,q)
                x=np.arange(1<<n)
                z=np.array(S)
                r=np.array([v.bit_count() for v in x.tolist()])
                wt=q**r*(1-q)**(n-r)
                mv=x!=z
                transfer=np.array([(a&~b).bit_count() for a,b in enumerate(S)])
                off=wt*mv*y*y/4
                M=off.sum()
                assert 0<M<=y*y/4+1e-12
                # Flip and common occupancy statistics of generator entries
                b=2*(off@transfer)/(n*M)
                c=(off@(r-transfer))/(n*M)
                assert b+c<=1+1e-12
                # Use the actual off-diagonal contraction vector, by pairing
                # each x with the string obtained by changing the same bit
                # on both input and output. Basis arrays are real here.
                E=y*(m*r-.5*mv)
                G=[]
                overlap=0.
                for i in range(n):
                    bit=1<<i
                    occupied=x&bit!=0
                    out=z&bit!=0
                    p=f*(wt@(occupied&~out))/q
                    cost=(wt@(E*occupied))/q-(wt@(E*~occupied))/(1-q)
                    G.append(L*p-cost)
                    keep0=(~occupied)&(~out)
                    keep1=occupied&out
                    common=keep0 & (z[x^bit]==(z^bit))
                    cross=np.sqrt(off[common]*off[(x[common]^bit)]).sum()
                    overlap+=((1-q)*off[keep0].sum()+q*off[keep1].sum()+2*sqrt(q*(1-q))*cross)/M
                    ports+=1
                lower=1-(sqrt(max(0,(1-q)*(1-b-c)))+sqrt(q*c))**2
                assert lower<=1-overlap/n+1e-10
                assert abs(b*M*2*f/y**2-q*(wt@transfer)*f/(n*q))<1e-11
                assert min(G)<=np.mean(G)+1e-12
                mode=int(n*q)
                a=atom(n-1,mode,q)
                assert np.mean(G)<=scalar(m-a,L)+1e-10
                cases+=1
    print("Rotating permutations, support inequalities and mean scores",cases,"ports",ports)

def atom(n,j,q):
    return exp(lgamma(n+1)-lgamma(j+1)-lgamma(n-j+1)+j*log(q)+(n-j)*log1p(-q))

def finite(n,t,q,m,L):
    # A sharper finite tag choice than the simple asymptotic t=floor(n**.25).
    # Unimodal residue mass <= 1/B + a by disjoint block averages on both sides
    # of the mode, dropping at most one maximal term. Use this inequality instead
    # of a central-window estimate in this numerical illustration.
    B=n//t
    assert q*n+n**.75<(n-t)/2
    assert B>=1
    badtag=B*(1-q)**t/((1-q/(1-q))*q)
    threshold=n*q+n**.75
    badcount=(n-1)*q*(1-q)/(threshold-1-(n-1)*q)**2
    a=atom(n-1,int(n*q),q)
    tag_port=1/B+a
    y=pi-asin(2*m/L)
    f=sin(y/2)**2
    floor=L*max(0,1-tag_port-badtag-badcount)*f-m*y-y/2*(badtag+badcount)
    ceiling=scalar(m-a,L)
    return floor,ceiling

def support_check():
    # Independent small random k-body models, built from charge-preserving
    # local swaps wrapped in diagonal projectors. Sum can have cancellations.
    rng=np.random.default_rng(584012)
    checks=0
    for n in range(3,9):
        for k in range(2,n+1):
            for q in (.11,1/3,.48):
                A=np.zeros((2**n,)*2,complex)
                strings=np.arange(1<<n)
                count=np.array([x.bit_count() for x in strings.tolist()])
                for _ in range(20):
                    order=rng.choice(n,k,replace=False)
                    rise=1<<order[0]
                    fall=1<<order[1]
                    subset=sum(1<<i for i in order[2:])
                    val=0 if rng.random()<.5 else subset
                    chosen=strings[(strings&subset==val)&(strings&rise==0)&(strings&fall!=0)]
                    moved=chosen^rise^fall
                    z=complex(*rng.normal(size=2))
                    A[moved,chosen]+=z
                    A[chosen,moved]+=z.conjugate()
                T=A*np.sqrt(q**count*(1-q)**(n-count))[None,:]
                T/=np.linalg.norm(T)
                pair=T.reshape([2]*(2*n))
                b=c=degree=0.
                for i in range(n):
                    v=np.moveaxis(pair,(i,n+i),(0,1)).reshape(2,2,-1)
                    degree+=1-np.linalg.norm(sqrt(1-q)*v[0,0]+sqrt(q)*v[1,1])**2
                    b+=(np.linalg.norm(v[0,1])**2+np.linalg.norm(v[1,0])**2)/n
                    c+=np.linalg.norm(v[1,1])**2/n
                assert n*(1-(sqrt((1-q)*(1-b-c))+sqrt(q*c))**2)<=degree+1e-10
                assert degree<=k+1e-10
                checks+=1
    print("Independent term-order controls",checks)

if __name__=="__main__":
    exhaustive()
    support_check()
    print("q=1/3, m=2, reward 8; bounds are analytic evaluations, no large matrix")
    print("n  tag size   worst-site lower   limiting optimum   mean upper")
    for n,t in [(10**5,80),(10**6,96),(10**7,112)]:
        lo,hi=finite(n,t,1/3,2,8)
        print(n,t,f"{lo:.6f} {scalar(2,8):.6f} {hi:.6f}")
        assert 0<lo<scalar(2,8)<hi
    q=Fraction(1,3)
    print("Asymptotic minimum flip fraction",2*q,"term-order lower",3*q-2*q*q)
