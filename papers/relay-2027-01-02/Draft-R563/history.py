"""Finite checks for History.md with exact integer counts and rational sums."""
from itertools import product
from fractions import Fraction
def run(k,t):
    start=(0,)*t
    def step(x,v):return ((x[-1]+v)%k,)+x[:-1]
    for i in range(1,t+2):
        words=product(range(k),repeat=i)
        end=set()
        score=0
        for word in words:
            x=start
            for v in word:x=step(x,v)
            end.add(x)
            score+=x[0]==word[-1]
        assert len(end)==k**min(i,t)
        assert score==(k**i if i<=t else k**(i-1))
    print("letters",k,"slots",t,"first",t,"perfect, next",Fraction(score,k**(t+1)))
for k,t in [(2,5),(3,4),(5,3)]:run(k,t)
before=[(0,0),(1,1)]
after=[(m^e,e) for m,e in before]
assert after==[(0,0),(0,1)]
print("correlated reset",before,after,"environment unchanged")
for q in [8,32,128,512]:
    tail=sum((Fraction(1,j*(j+1)) for j in range(q+2,2*q+1,2)),Fraction(0))
    assert tail>=Fraction(1,12*q)
print("even-projector truncation: omitted partial sums exceed 1/(12q)")
