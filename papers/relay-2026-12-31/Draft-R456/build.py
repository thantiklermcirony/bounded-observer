"""Counts for the local-shell construction. Python 3.11, exact integers."""
from fractions import Fraction as F
from itertools import product
from math import floor, log2, comb, prod


def design(p, levels, K, Q, b):
    d=len(p)
    v=[x-F(1,d) for x in p]
    a=sum(x*y for x,y in zip(v,levels))
    D=log2(d)+sum(float(x)*log2(float(x)) for x in p if x)
    assert K*abs(a)>sum(abs(y) for y in levels)
    assert Q*log2(Q)/(K*(Q-1))<D
    choices=[]
    for x in v:
        l=floor(K*x)
        t=K*x-l
        choices.append([(l,1-t),(l+1,t)] if t else [(l,F(1))])
    charge=[0]*d
    mean=[0]*d
    mass=F()
    shell=1
    energy=F()
    n=0
    for path in product(*choices):
        r,prob=zip(*path)
        weight=prod(prob)
        g=sum(x*y for x,y in zip(r,levels))
        assert g*a>0
        l=floor(b*weight/(K*(Q-1)))
        m=Q*l
        n+=m
        count=comb(m,l)*(Q-1)**(m-l)
        shell*=count
        assert count*(m+1)>=Q**m
        mass+=weight
        for i,x in enumerate(r):
            mean[i]+=weight*x
            charge[i]+=l*(Q-1)*x
        energy+=abs(g)*m
    assert mass==1 and mean==[K*x for x in v]
    assert energy*(Q-1)==Q*abs(sum(x*y for x,y in zip(charge,levels)))
    max_res=max(abs(b*x-c) for x,c in zip(v,charge))
    assert max_res <= (2**d)*(K+1)*(Q-1)
    assert log2(shell)<=n*log2(Q)+1e-7
    print(f"{Q} {b:7} {n:7} {float(a):9.5f} {float(energy/b):9.6f} "
          f"{float(Q*abs(a)/(Q-1)):9.6f} {float(max_res):8.2f} {n*log2(Q)-log2(shell):9.3f}")


if __name__ == "__main__":
    print("Exact cell counts. Active shell only. No reserve or gate overhead in rows.")
    print("Q   block   cells      gain    span/b     limit  residual lost-bits")
    for p,levels,K in [([F(1,4),F(3,4)],[0,1],16),
                       ([F(3,4),F(1,4)],[0,1],16),
                       ([F(1,10),F(1,5),F(7,10)],[0,1,F(7,3)],32)]:
        for Q in [2,4]:
            for b in [1024,8192,65536,524288]:
                design(p,levels,K,Q,b)
    print("Collective binary version. Full support counted, no charge rounding.")
    for n in [16,64,256,1024]:
        assert comb(n,n//2)*(n+1)>=2**n
        energy=[F((n-2*k)**2,n) for k in range(n+1)]
        assert min(energy)==0 and max(energy)==n
        assert max(abs(a-b) for a,b in zip(energy,energy[1:]))/2==F(2*(n-1),n)
    print("All signed vector, multiplicity and collective endpoint checks passed.")
