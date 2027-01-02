"""Exact integer moment facets and sparse-state bounds for Size.md."""
from fractions import Fraction as F
from math import comb, factorial, prod, lcm, sqrt
from itertools import combinations


def moments(N, h, s):
    # K=number of negative star signs divided by two. The evaluation
    # on an unconditioned product also uses half-integers.
    v = (1-s)/2
    S = [1]
    seq = []
    for j in range(2*h+1):
        e = sum(S[l]*comb(N,l)*factorial(l)*v**l for l in range(j+1))
        seq.append(e/2**j)
        S = [0]+[S[l-1]+l*S[l] for l in range(1,len(S))]+[1]
    return seq


def rays(M,h):
    # grid K=0,...,M, degree 2h. Disjoint adjacent pairs.
    for cap in (False,True):
        k = h-int(cap)
        start = int(cap)
        stop = M-start
        for seq in combinations(range(start,stop-k+1),k):
            nodes = tuple(b for j,x in enumerate(seq) for b in (x+j,x+j+1))
            yield ((0,)+nodes+(M,),-1) if cap else (nodes,1)


def coeff(nodes):
    p=[1]
    for x in nodes:
        p=[-x*p[0]]+[p[i-1]-x*p[i] for i in range(1,len(p))]+[p[-1]]
    return p


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def reconstruct(nodes, moment):
    weights=[]
    for j,x in enumerate(nodes):
        others=nodes[:j]+nodes[j+1:]
        weights.append(dot(coeff(others),moment)/prod(x-z for z in others))
    assert min(weights)>=0
    for j,nu in enumerate(moment):
        assert sum(w*x**j for x,w in zip(nodes,weights))==nu
    return weights


def endpoints(N,h,t):
    # Integer evaluation of each facet, fraction comparisons by products.
    assert N>4*h and h>=2
    p=moments(N,h,t)
    s=moments(N,h,1/t)
    D=lcm(*(z.denominator for z in p+s))
    base=[int(z*D) for z in p]
    slope=[int((z-y)*D) for z,y in zip(s,p)]
    a0=t**N/(1+t**N)
    M=N//2
    if N<20:
        # Direct conditional Gibbs moments.
        raw=[comb(N,2*k)*((1-t)/2)**(2*k)*((1+t)/2)**(N-2*k)
             for k in range(M+1)]
        for j in range(2*h+1):
            val=sum(x*k**j for k,x in enumerate(raw))/sum(raw)
            assert val==p[j]+a0*(s[j]-p[j])
    lo=hi=None
    count=0
    for nodes,sign in rays(M,h):
        c=coeff(nodes)
        x=sign*dot(c,base)
        y=sign*dot(c,slope)
        if y>0 and (lo is None or -x*lo[1]>lo[0]*y):
            lo=(-x,y,nodes)
        elif y<0 and (hi is None or x*hi[1]<-hi[0]*y):
            hi=(x,-y,nodes)
        if y==0:
            assert x>0
        count+=1
    assert count==comb(M+1-h,h)+comb(M-h,h-1)
    low,high=F(*lo[:2]),F(*hi[:2])
    assert low<a0<high
    for a,nodes in ((low,lo[2]),(high,hi[2])):
        vec=[F(x+a*y,D) for x,y in zip(base,slope)]
        weights=reconstruct(nodes,vec)
        # Independent check of all distinct-sign moments by sampling
        # j sites without replacement from each count class.
        for j in range(2*h+1):
            obs=0
            for k,w in zip(nodes,weights):
                obs+=w*sum((-1)**i*comb(2*k,i)*comb(N-2*k,j-i)
                           for i in range(j+1))/comb(N,j)
            assert obs==t**j+a*(t**(-j)-t**j)
    return low,high,count


def check_symmetric():
    # Exact truncated moments on approximate normal quadrature nodes.
    # At h=2 the roots of the monic H5 are known explicitly.
    t=F(1,2)
    x,y=sqrt(5-sqrt(10)),sqrt(5+sqrt(10))
    roots=(-y,-x,0,x,y)
    print("Symmetric Gibbs-moment witnesses. N, bin support, depth, work lower per J")
    for N in (256,1024,4096):
        a0=t**N/(1+t**N)
        nodes=tuple(sorted(round((N*(1-t)-sqrt(N*(1-t*t))*z)/4) for z in roots))
        p=moments(N,2,t)
        s=moments(N,2,1/t)
        weights=reconstruct(nodes,[u+a0*(v-u) for u,v in zip(p,s)])
        assert min(weights)>0
        depth=min(min(b-a-1 for a,b in zip(nodes,nodes[1:])),min(nodes))
        assert depth>=1
        gain=F(0)
        for k,w in zip(nodes,weights):
            count=comb(N,2*k)
            slots=0
            for j in range(depth,0,-1):
                slots+=comb(N,2*k-2*j)
                gain+=4*w*min(F(slots,count),1)
        eps=F(1,2**N)
        work=(1-eps)*gain-2*N*eps
        assert work>0
        print(N,nodes,depth,f"{float(work):.8f}")
    print("Limiting supremum per J",9/16)


def report():
    cases=facets=0
    print("Positive and negative widths measured from Gibbs, each divided by its limiting estimate")
    print("h    t    N    upper ratio    lower ratio    two-X upward    two-X downward")
    for h,t,sizes in [(2,F(1,2),[9,16,31,64,127,256,511,1024]),
                      (2,F(2,3),[13,48,95,192]),(3,F(1,2),[13,24,49,96,151])]:
        v=1-t*t
        plus=factorial(h-1)*t**(2*h)/v**(h-1)
        minus=factorial(h)*t**(2*h)/v**h
        for N in sizes:
            lo,hi,total=endpoints(N,h,t)
            a0=t**N/(1+t**N)
            rp=(hi-a0)*N**(h-1)/plus
            rm=(a0-lo)*N**h/minus
            scale=(t**-2-t*t)/2
            print(f"{h}  {t} {N:5}   {float(rp):.8f}    {float(rm):.8f}"
                  f"    {float((hi-a0)*scale):.8g}    {float((a0-lo)*scale):.8g}")
            cases+=1
            facets+=total
    print("Exact endpoint pairs",cases,"facet inequalities",facets)
    print("Sparse vertex laws. Support bound, target count cap, work lower per J, TV deficit upper")
    for N,h in [(96,2),(256,2),(512,2),(512,32)]:
        t=F(1,2)
        eps=F(1,2**N)
        M=sum(comb(N,j) for j in range(2*h+1))
        cap=2*h+2
        assert M<=comb(N,cap)
        m1=(t+t**(N-1))/(1+t**N)
        gain=N*(1-m1)-2*cap-2*N*eps
        p=(1-t)/2
        mass=2*sum(comb(N,k)*p**k*(1-p)**(N-k) for k in range(0,cap+1,2))/(1+t**N)
        assert gain>0 and mass+eps<1
        print(N,h,M,cap,f"{float(gain):.6f}",f"{float(mass+eps):.6g}")
    check_symmetric()
    print("PASS")


if __name__=="__main__":
    report()
