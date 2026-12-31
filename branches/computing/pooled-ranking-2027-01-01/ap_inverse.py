"""Exact one-row AP inverse. Standard library, no access to the original score."""
from fractions import Fraction as Q
from itertools import product
from math import comb
from random import Random

def ap(p, n):
    # Direct sum over thresholds, with all tied rows treated together.
    return sum((Q(v * sum(p[i:]), sum(p[i:])+sum(n[i:]))
                for i,v in enumerate(p) if v), Q(0))/sum(p)

def signature(p, n):
    def add(v, j):
        return v[:j]+(v[j]+1,)+v[j+1:]
    return tuple((ap(add(p,i),n), ap(p,add(n,i))) for i in range(len(p)))

def recover(P, N, answers):
    """Restore the two histograms. Input sorted from the lowest level upwards."""
    assert P > 0 and N >= 0 and answers
    positive, negative = [], []
    A = Q(0)
    T, D = P, P + N
    for j,(a,b) in enumerate(answers):
        z = (P+1)*a-P*b-A
        if j:
            w = P*(answers[j-1][1]-b)
            if T == 0:
                D = 1/z-1
                assert D.denominator == 1
                D = int(D)
            else:
                lo,hi = T,D
                while lo < hi:
                    h = (lo+hi)//2
                    if w*h*(h+1)>T*T or Q(T+1,h+1)+w*h/T<=z:
                        hi = h
                    else:
                        lo = h+1
                D = lo
        count = z*(D+1)-T-1
        assert count.denominator==1 and 0<=count<=T<=D
        v=int(count)
        if j:
            assert w == (Q(v*T,D*(D+1)) if D else 0)
            negative.append(previous-D-positive[-1])
        positive.append(v)
        previous=D
        A+=Q(v,D+1)
        T-=v
    negative.append(D-positive[-1])
    assert T==0 and min(negative)>=0 and sum(negative)==N
    return tuple(positive),tuple(negative)

def hist(k,m):
    if k==1:
        yield (m,)
    else:
        for v in range(m+1):
            for tail in hist(k-1,m-v):
                yield (v,)+tail

def main():
    allcases=0
    for k in range(1,6):
        for P,N in product(range(1,5),range(5)):
            seen=set()
            for p,n in product(hist(k,P),hist(k,N)):
                s=signature(p,n)
                assert recover(P,N,s)==(p,n)
                assert s not in seen
                seen.add(s)
            assert len(seen)==comb(k+P-1,P)*comb(k+N-1,N)
            allcases+=len(seen)
    print('Exact AP reconstructions, exhaustive:', allcases)
    g=Random(558)
    for _ in range(200):
        k=g.randint(2,16)
        p,n=(tuple(g.choice([0,0,g.randrange(10**10)]) for _ in range(k)) for _ in range(2))
        if not sum(p): p=(1,)+p[1:]
        assert recover(sum(p),sum(n),signature(p,n))==(p,n)
    print('Sparse, large and empty-top checks:',200)
    lo,hi=(1,0),(0,1)
    assert ap(lo,lo)==ap(hi,hi)==Q(1,2)
    print('Same current AP, new high positive:',signature(lo,lo)[1][0],signature(hi,hi)[1][0])
    h=2**56
    a,b=signature((h,0),(h,0)),signature((0,h),(0,h))
    rounded=lambda seq:tuple(tuple(map(float,row)) for row in seq)
    assert a!=b and rounded(a)==rounded(b)
    print('Two distinct exact signatures coincide in binary64:',rounded(a))
    K=63487
    v=comb(500000+K-1,K-1)
    print('Minimum fixed-length bits, 500000 per label, 63487 levels:',(v*v-1).bit_length())

if __name__ == '__main__':
    if not __debug__: raise RuntimeError('Enable assertions.')
    main()
