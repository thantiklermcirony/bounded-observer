"""Directed runs. Synthetic checks for Arrow.md and Trial.md."""
from itertools import product
from math import log, ceil


def rel(p,b):
    return (p*log(p/b) if p>0 else 0) + ((1-p)*log((1-p)/(1-b)) if p<1 else 0)


def cost(T,p):
    n=2*T
    return (2*p-1)*log(n-1) if p<=1-1/n else rel(p,1/n)


def windows():
    count=0
    for n in range(1,10):
        for w in product((-1,0,1),repeat=n):
            # Pair each periodic increment sequence with its negative reverse.
            pos=[0]*n
            neg=[0]*n
            for T in range(1,8):
                for i in range(n):
                    if pos[i]==T-1 and w[(i+T-1)%n]==1:
                        pos[i]+=1
                    if neg[i]==T-1 and w[(i-T)%n]==-1:
                        neg[i]+=1
                both=sum(u==v==T for u,v in zip(pos,neg))
                ok=pos.count(T)+neg.count(T)
                assert ok+2*(T-1)*both<=n
                assert 2*T*both<=n
                for y in (1,2*T-1,2*T+3):
                    lhs=n+ok*(y-1)+both*(y-1)**2
                    assert (2*T)*lhs<=n*max(2*T*y,2*T+y*y-1)
                count+=1
    print("periodic sign windows checked",count)


def launches():
    tested=0
    for T in [1,2,3,6,16,100,500]:
        n=2*T
        for numerator in range(501):
            p=.5+numerator/1000
            high=1-1/n
            weight=1. if p>=high else (p-.5)/(high-.5)
            turn=max(high,p)
            P=[(1-weight)/2]*2+[weight*turn]+[weight*(1-turn)/(n-1)]*(n-1)
            Q=[(1-weight)/2]*2+[weight/n]*n
            assert abs(sum(P)-1)<1e-10 and abs(sum(Q)-1)<1e-10
            assert abs(P[0]+P[2]-p)<1e-12
            assert P[0]==P[1] and all(P[2+k]==P[2+(-k)%n] for k in range(n))
            d=sum(x*log(x/y) for x,y in zip(P,Q) if x)
            assert abs(cost(T,p)-d)<1e-10
            if p<1:
                y=n-1 if p<=high else ((n-1)*p/(1-p))**.5
                dual=2*p*log(y)-log(max(y,1+(y*y-1)/n))
                assert abs(d-dual)<1e-10
            tested+=1
    print("matching launch laws",tested)


if __name__=="__main__":
    windows()
    launches()
    print("T any-direction bits at 95%   even bits at 95%  even bits at certainty")
    for T in [1,2,3,4,8,16,32,128,1024]:
        print(T,*[f"{x/log(2):.6f}" for x in (rel(.95,.5),cost(T,.95),cost(T,1))])
    for T in range(1,41):
        for lag in range(1,2*T):
            lo = (lag-1)//2
            assert lag-lo<=T and lo+1<=T
            for labels in range(3,14):
                assert (2*lo-lag)%labels != (2*(lo+1)-lag)%labels
    for m in [3,4,5]:
        # Reversing the labels defeats a claim for time-even readings.
        assert all((-((-x+1)%m))%m==(x-1)%m for x in range(m))
    print(f"Entropy alone gives {(1+log(16)/log(31))/2:.8f}")
    pmax=(1+2**(-.5))/2
    for err in [0.,.01]:
        n=ceil(log(.05)/log(pmax+err))
        print(f"T=16 d<=16 bound {pmax:.8f} error {err:.2f} attempts {n} false positive <= {(pmax+err)**n:.8f}")
