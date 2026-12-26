"""R194, exact finite-controller score checks and a hypothetical sampling design."""
from fractions import Fraction as F
from math import log,sqrt
from itertools import product


def score(L,p):
    assert L>=2 and 0<p<=1
    weights=[p**i for i in reversed(range(L-1))]
    return [sum(weights[:j],F(0))/sum(weights) for j in range(L)],p**(L-1)/sum(weights)


def mean(f,counts):
    assert len(f)==len(counts) and min(counts)>=0 and sum(counts)>0
    return sum(x*y for x,y in zip(f,counts))/sum(counts)


def decision(base,accepted,N,p0,K=13,alpha=.05,rho=.005,e=.010):
    n,m=sum(base),sum(accepted)
    assert 0<=m<=N and n>0
    if not m:
        return False
    f,c=score(len(base),p0)
    D=mean(f,base)-mean(f,accepted)
    b=log(2*K/alpha)
    lower=(1-rho)*max(0,m/N-sqrt(b/(2*N)))
    upper=float(D)+sqrt(b*(1/n+1/m)/2)+rho+e
    print(f"L={len(f)}, genuine rate >= {lower:.7f}, score <= {upper:.7f}, required >= {float(c):.7f}.")
    return lower>=p0 and upper<c


def main():
    for L,p in product(range(2,16),[F(1,20),F(11,20),F(9,10),F(1)]):
        f,c=score(L,p)
        T=[F(1)]+[F(0)]*L
        for j in reversed(range(1,L)):
            T[j]=c+T[j+1]/p
        assert T[1]==p
        initial=[x-y for x,y in zip(T,T[1:])]
        success=initial[1:]+[0]
        assert mean(f,initial)-mean(f,success)==c
        assert all(sum(initial[j:])-sum(success[j:])/p==c for j in range(1,L))
    print("56 sharp cases checked exactly including deterministic success.")
    # Two disjoint chains, 1 -> 0 and 4 -> 3, each with probability one half.
    before=[0,1,0,1]
    after=[1,0,1,0]
    assert max(sum(before[j:])-sum(after[j:]) for j in range(4))==1
    assert mean([0,1,0,1],before)-mean([0,1,0,1],after)==1
    print("Disjoint chains: largest energy-tail drop 0.5, rank-score drop 1.")
    base=[1000,700,500,300]
    accepted=[1200,840,600,360]
    assert decision(base,accepted,5000,F(11,20))
    assert not decision(base+[0],accepted+[0],5000,F(11,20))
    assert not decision(base,[0]*4,5000,F(11,20))
    assert not decision(base,[600,420,300,180],5000,F(11,20))
    print(f"Hypothetical 13-setting cost {13*(sum(base)+5000)} independent starts.")


if __name__=="__main__":
    main()
