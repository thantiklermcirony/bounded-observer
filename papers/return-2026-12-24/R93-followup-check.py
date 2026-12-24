"""Local check of R93 follow-up. No observations used."""
from fractions import Fraction as F
from random import Random
rng=Random(936)
for run in range(500):
    m=F(rng.randint(1,1000),rng.randint(1,1000))
    d=F(rng.randint(1,1000),rng.randint(1,1000))
    km=d*d/(2*(m+d))
    K=[km*F(rng.randint(0,100),100) for _ in range(9)]
    w=[rng.randint(1,100) for _ in K]
    def avg(f):return sum(b*f(x) for x,b in zip(K,w))/sum(w)
    for mode in range(3):
        if mode==1: K=[km*(i%2) for i in range(9)]
        if mode==2: K=[km*F(1,3)]*9
        mu=avg(lambda k:(d-k)/2)
        kbar=d-2*mu
        threeP=avg(lambda k:d-k+k*(2*m+k)/(m+k))
        low=d+m*kbar/(m+km)
        high=d+m*kbar/(m+kbar)
        assert d<=low<=threeP<=high
        if mode==1: assert low==threeP
        if mode==2: assert high==threeP
print('PASS 1500 exact rational ensembles, including both extremizers.')
