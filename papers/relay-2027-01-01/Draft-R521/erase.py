"""Recheck the stationary block obstruction. Python standard library."""
from fractions import Fraction as F
from itertools import product
from math import comb

theta = F(1,3)
signs = list(product((-1,1), repeat=4))
def score(w):
    a,b,c,d=w
    return a*d*(b-c)

prob = {w:(1+theta*score(w))/16 for w in signs}
assert sum(prob.values())==1 and min(prob.values())>0

def piece(start, size):
    d={}
    for w,p in prob.items():
        v=w[start:start+size]
        d[v]=d.get(v,0)+p
    return d

def chunks(phase,n):
    while n:
        b=min(n,4-phase)
        yield piece(phase,b)
        phase=0
        n-=b

def histogram(phase,n):
    v=[F(1)]
    for d in chunks(phase,n):
        u=[F(0)]*(len(v)+len(next(iter(d))))
        for w,p in d.items():
            for i,h in enumerate(v):
                u[i+w.count(1)]+=h*p
        v=u
    return v

for phase in range(4):
    for size in range(1, min(3,4-phase)+1):
        assert set(piece(phase,size).values())=={F(1,2**size)}
    for n in range(33):
        assert histogram(phase,n)==[F(comb(n,k),2**n) for k in range(n+1)]
print("Conditional histogram laws match iid for 4 phases, lengths 0 to 32")
def word(phase,w):
    p=F(1)
    for d in chunks(phase,len(w)):
        b=len(next(iter(d)))
        p*=d[w[:b]]
        w=w[b:]
    return p
D={w:sum(word(phase,w) for phase in range(4))/4 for w in signs}
assert sum(D.values())==1
T=sum(p*score(w) for w,p in D.items())
assert T==theta/2
print("Ordered mean score",T,"instead of zero")
print("Ordered TV at four",sum(abs(x-F(1,16)) for x in D.values())/2)
for n in range(1,6):
    for w in product((-1,1), repeat=n):
        p=sum(word(i,w) for i in range(4))
        assert p==sum(word(i,(s,)+w) for s in (-1,1) for i in range(4))
        assert p==sum(word(i,w+(s,)) for s in (-1,1) for i in range(4))
print("Checked both consistency directions for all words of lengths 1 to 5")
