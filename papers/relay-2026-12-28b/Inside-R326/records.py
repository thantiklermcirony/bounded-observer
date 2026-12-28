"""Exact SIC overlap totals for synthetic records, no pair array."""
from itertools import product
from random import Random
from fractions import Fraction
from math import prod

def total(words):
    k = len(words[0])
    hist = [0]*4**k
    for word in words:
        assert len(word)==k
        addr = 0
        for v in word:
            assert v in range(4)
            addr=4*addr+v
        hist[addr]+=1
    z=hist.copy()
    for j in range(k):
        s=4**j
        for base in range(0,len(z),4*s):
            for offset in range(s):
                indices=[base+offset+i*s for i in range(4)]
                row=sum(z[t] for t in indices)
                for t in indices:
                    z[t]=6*z[t]-row
    return sum(x*y for x,y in zip(hist,z))
def examples(words,b):
    n=len(words)
    k=len(words[0])
    assert n%b==0 and n>b
    w=total(words)
    within=sum(total(words[i:i+b]) for i in range(0,n,b))
    L=Fraction(w,n*n)
    U=Fraction(w-n*5**k,n*(n-1))
    B=Fraction(w-within,n*(n-b))
    assert n*L-(n-1)*U == 5**k
    assert n*L-(n-b)*B == Fraction(within,n)
    assert all((v-m*5**k)%12==0 for v,m in [(w,n*n),(w-within,n*(n-b))])
    def direct(allowed):
        return sum(prod(6*(a==b)-1 for a,b in zip(x,y))
                   for i,x in enumerate(words) for j,y in enumerate(words) if allowed(i,j))
    assert w==direct(lambda i,j:True)
    assert w-within==direct(lambda i,j:i//b!=j//b)
    assert U==Fraction(direct(lambda i,j:i!=j),n*(n-1))
    return L,U,B
if __name__=="__main__":
    rng=Random(326)
    for k in range(1,7):
        for trial in range(10):
            words=[tuple(rng.randrange(4) for _ in range(k)) for _ in range(40)]
            for b in (1,4,10):
                examples(words,b)
    print("180 product tests passed against direct ordered pairs.")
    x=[(0,),(0,),(1,),(1,)]
    y=[(0,),(1,),(0,),(1,)]
    for v in x,y:
        print(v,"L U B",*(str(t) for t in examples(v,2)))
    assert examples(x,2)[:2]==examples(y,2)[:2] and examples(x,2)[2]!=examples(y,2)[2]
