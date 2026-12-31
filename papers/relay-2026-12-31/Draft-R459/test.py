"""R459. One-qubit adaptive readout of a known equally spaced spectrum."""
import math
from fractions import Fraction as F
from itertools import product
from collections import Counter


def path(s,j,m,spacing,lowest,errors):
    # s = actual hidden label; j = reported label. Measure bits low to high.
    prob=1.
    for b in range(m):
        t=math.pi/(spacing*2**(b+1))
        old=j%(1<<b)
        answer=(j>>b)&1
        phase=2*(lowest+s*spacing)*t - 2*(lowest+old*spacing)*t + errors[b]
        prob*=(1+(-1)**answer*math.cos(phase))/2
    return prob


def readout():
    for m in (2,3,4,6):
        n=2**m
        wrong=[]
        for s in range(n):
            for offset in (0.,-3.,1.7):
                for eps in (0.,.04,-.04):
                    row=[path(s,j,m,1.25,offset,[eps]*m) for j in range(n)]
                    assert abs(math.fsum(row)-1)<1e-10
                    assert 1-row[s]<=m*eps**2/4+1e-11
                    wrong.append(1-row[s])
        print(f"m={m} largest tested failure {max(wrong):.9f}   cap {m*.04**2/4:.9f}")
    # Two different weighted lists induce the exact same uniform label law.
    for ws in [(1,2,4,8),(1,2,4,1,7)]:
        sets=list(product([0,1],repeat=len(ws)))
        labels=[sum(w*v for w,v in zip(ws,c)) for c in sets]
        counts=Counter(labels)
        assert sorted(counts)==list(range(16))
        state=[F(1,16*counts[s]) for s in labels]
        assert all(sum(h*c[i] for c,h in zip(sets,state))==F(1,2) for i in range(len(ws)))
        assert sum(state)==1
        probs=[sum(float(z)*path(s,j,4,1.,-7.5,[.04]*4)
                   for s,z in zip(labels,state)) for j in range(16)]
        if len(ws)==4:
            prior=probs
        else:
            assert max(abs(a-b) for a,b in zip(prior,probs))<1e-12
    print("Four and five sites agree with the same phase offsets.")


def log_bracket(x):
    assert F(1,2)<=x<=2
    if x<1:
        a,b=log_bracket(1/x)
        return -b,-a
    u=(x-1)/(x+1)
    lo=sum(2*u**(2*k+1)/(2*k+1) for k in range(18))
    return lo,lo+2*u**37/(37*(1-u*u))


def risk():
    N=16
    e=F(1,4)
    threshold=F(1,8)
    bias=F(1,32)
    copies=65536
    assert 4*F(1,25)**2/4<=bias/N
    C=F(2,N)*((1-e)*log_bracket(2*(1-e))[0]+
              (1+e)*log_bracket(2*(1+e)/3)[0])
    assert C>F(95,10000)
    dist=(threshold-bias)/N
    assert dist==(e-bias-threshold)/N
    upper=(1+e)/N
    exponent=copies*dist**2/(2*upper)
    assert exponent==F(72,5)
    # 32 exp(-14.4) < 0.000018 by a positive partial series for exp.
    assert sum(exponent**i/math.factorial(i) for i in range(60)) > F(32,1)/F(18,10**6)
    print("N=16, copies",copies,"waiting slots",copies*4)
    print("accept inclusive counts",(1-threshold)*copies/N,(1+threshold)*copies/N)
    print(f"correlation price {float(C):.10f} nats, above 0.0095")
    print("rational exponent",exponent,"both decision errors below 0.000018")


if __name__=="__main__":
    readout()
    risk()
