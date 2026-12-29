"""R370. Exact support and repeated parking controls. Python standard library."""
from fractions import Fraction as F
from math import log2, log1p, log, ceil, expm1, comb
from itertools import product
from random import Random

def h(p):
    if not 0<p<1:
        return 0.
    return -p*log2(p)-(1-p)*log2(1-p)

def park(n,r):
    d=(n+1)*r
    V=list(range(2*d))
    for j in range(r):
        orbit=[d+j]+[j+i*r for i in range(n+1)]
        for a,b in zip(orbit,orbit[1:]+orbit[:1]):
            V[a]=b
    assert sorted(V)==list(range(2*d))
    for start in [0,d]:
        for j in range(r):
            z=start+j
            for _ in range(n):
                z=V[z]
                assert z<d
            if start==0:
                assert V[z]>=d
    return d

def exact_transcript(n,p):
    tvar=F(0)
    total=F(0)
    for word in product((0,1),repeat=n+1):
        flips=sum(x!=y for x,y in zip(word,word[1:]))
        model=F(1,2) if not flips else F(0)
        alt=p**flips*(1-p)**(n-flips)/2
        total+=alt
        tvar+=abs(model-alt)/2
    assert total==1 and tvar==1-(1-p)**n

def max_cooling(D,s,probs):
    d=len(probs)
    q=sorted(probs,reverse=True)
    k,l=divmod(s*d,D)
    top=sum(q[:k],F(0))+(F(l,D)*q[k] if l else 0)
    brute=sum(sorted(q*D,reverse=True)[:s*d],F(0))/D
    assert brute==top
    return top

if __name__=='__main__':
    for n in (1,2,4,16,100):
        for r in (1,2,7):
            assert park(n,r)==(n+1)*r
        print('N=%3d same dormant flag %.6f clean bits, fresh flags %d bits'%(n,log2(n+1),n))
    rng=Random(370)
    for _ in range(100):
        D=rng.randrange(2,12)
        s=rng.randrange(1,D)
        z=[rng.randrange(1,12) for _ in range(rng.randrange(1,9))]
        max_cooling(D,s,[F(x,sum(z)) for x in z])
    print('100 sorted-spectrum comparisons passed')
    eps=F(1,100000)
    assert max_cooling(4,2,[1-eps,eps])==1-eps
    for n in range(1,13):
        exact_transcript(n,eps)
    print('All root sign histories for 1 through 12 gaps attain the variation bound')
    eps=float(eps)
    print('epsilon %.8f, deficit per fresh flag %.9f bits'%(eps,1-h(eps)))
    probability=lambda n:-expm1(n*log1p(-eps))
    for n in (1000,10000,100000):
        p=probability(n)
        print('N=%6d probability of a visible flip %.9f, best equal-prior success %.9f'%(n,p,(1+p)/2))
    n=ceil(log(.05)/log1p(-eps))
    assert probability(n-1)<.95<=probability(n)
    print('First N with >=95% detection and no false alarm:',n)
    n=100
    print('Same flag, N=100 approximate parking lower bound %.7f bits'%
          (log2(n+1)-(n+4)*h(eps)/2))
