"""Global phase-insensitive detector. Exact finite thresholds and limiting scale."""
from bound import F,overlap,matrix,comb,pi,cos,log
from math import exp,sqrt,sin
from itertools import combinations,product
from scipy.optimize import brentq
import numpy as np

def miss(d,n,passive):
    r=overlap(d,n)
    return r+(1-r)*F(1,2*n+1) if passive else r

def first(d,passive,q=F(1,20)):
    a,b=0,1
    while miss(d,b,passive)>q:a,b=b,2*b
    while b>a+1:
        m=(a+b)//2
        if miss(d,m,passive)>q:a=m
        else:b=m
    assert miss(d,b,passive)<=q<miss(d,b-1,passive)
    return b

def limiting(c):
    return 2*sqrt(pi*c)*sum(exp(-(pi*j)**2*c/4) for j in range(1,14,2))

def spectrum(d,n):
    # Analytic spectral evaluation of the finite matrix, including endpoint ratios.
    R=d+2
    x=np.arange(1,R,dtype=float)
    V=np.sin(pi*np.outer(x,x)/R)*sqrt(2/R)
    K=(V*np.cos(pi*x/(2*R))**(2*n))@V.T
    bs=[float(F(comb(2*n,n+j),4**n)) for j in range(d+1)]
    got=max(K[i,j]/bs[abs(i-j)] for i in range(d+1) for j in range(d+1))
    assert abs(float(overlap(d,n))-got)<1e-10

def bridges(d,n):
    # Direct coherent generation from a fixed initial level to a fixed terminal one.
    from bound import advance
    vals=[]
    for j in range(d+1):
        rows=[[int(x==j) for x in range(d+1)]]
        for _ in range(n):rows.append(advance(rows[-1]))
        for i,num in enumerate(rows[-1]):
            if num==0:continue
            states=[(i,1.)]
            for r in range(n,0,-1):
                nxt=[]
                for u,amp in states:
                    for z in (-1,0,0,1):
                        b=u-z
                        if 0<=b<=d and rows[r-1][b]:
                            nxt.append((b,amp*sqrt(rows[r-1][b]/rows[r][u])))
                states=nxt
            assert len(states)==num and all(b==j for b,a in states)
            assert max(abs(a-1/sqrt(num)) for b,a in states)<1e-12
            vals.append(sum(a for b,a in states)**2/comb(2*n,n+i-j))
    assert abs(max(vals)-float(overlap(d,n)))<1e-11

def haar(m,k,repeats=2304):
    sets=list(combinations(range(m),k))
    n=len(sets)
    # Johnson graph certificate on the diagonal, then a small Monte Carlo check.
    J=np.array([[int(len(set(a)-set(b))==1) for a in sets] for b in sets])
    assert abs(np.linalg.eigvalsh(k*(m-k)*np.eye(n)-J)[1]-m)<1e-10
    idx=np.array(sets)
    rng=np.random.default_rng(2840+10*m+k)
    number=(np.array([float(0 in v)-float(1 in v) for v in sets]))
    x=number/np.linalg.norm(number)
    deg2=k>=2 and m>=4
    if deg2:
        y=x*np.array([float(2 in v)-float(3 in v) for v in sets])
        y/=np.linalg.norm(y)
    observed=[]
    for _ in range(repeats):
        U,R=np.linalg.qr(rng.normal(size=(m,m))+1j*rng.normal(size=(m,m)))
        U*=R.diagonal()/abs(R.diagonal())
        W=np.linalg.det(U[idx[:,None,:,None],idx[None,:,None,:]])
        P=abs(W)**2
        assert max(abs(P.sum(axis=1)-1))<1e-12
        observed.append([sum((P@x)**2),sum((P@y)**2) if deg2 else 0.])
    mean=np.mean(observed,axis=0)
    target=[1/(m+1),1/comb(m+1,2) if deg2 else 0.]
    assert max(abs(mean-target))<.015
    print(m,k,'sample',np.round(mean,5),'theory',np.round(target,5))

def main():
    for d in range(5):
        for n in range(1,6):bridges(d,n)
    print('25 fixed-endpoint sequential constructions matched ideal projection optima.')
    print('D  ideal minimum N   passive sufficient N    scaled ideal    scaled passive')
    for d in [0,1,2,3,4,6,8,10,12,16,20]:
        m=first(d,False)
        n=first(d,True)
        assert n>=m
        spectrum(d,m)
        spectrum(d,n)
        print(d,m,n,f'{m/(d+2)**2:.8f}',f'{n/(d+2)**2:.8f}')
    c=brentq(lambda x:limiting(x)-.05,1.5,2.5)
    assert 1.85188651<c<1.85188652
    print(f'Asymptotic five percent constant {c:.10f}')
    print('Small Haar tests on diagonal differences of order one and two')
    for m,k in [(4,1),(4,2),(6,3)]:haar(m,k)
if __name__=='__main__':main()
