"""R333. Sharp single-order roughness bounds and indistinguishable single faces."""
from collections import Counter
from fractions import Fraction
from itertools import permutations,product
from math import factorial

def grid(n):
    v = [(i,j) for i in range(n) for j in range(n)]
    def shift(p,a,b):
        return ((p[0]+a)%n,(p[1]+b)%n)
    t = []
    for p in v:
        d = shift(p,1,1)
        t.extend(((p,shift(p,1,0),d),(p,d,shift(p,0,1))))
    return v,t


def ranks(face,values):
    return tuple(sorted(range(3),key=lambda j:values[face[j]]))


def indices(vertices,faces,values):
    twice = {v:2 for v in vertices}
    for f in faces:
        twice[f[ranks(f,values)[1]]]-=1
    assert all(k%2==0 for k in twice.values())
    return {v:k//2 for v,k in twice.items()}


def low(v,n):
    # R(i,j)=(i-j,i) is a 60-degree lattice rotation.
    for a,b in v:
        p = [((i+a)%n,(j+b)%n) for i,j in v]
        for _ in range(6):
            u = dict(zip(v,(n*i+j for i,j in p)))
            yield u
            yield {q:-u[q] for q in v}
            p = [((i-j)%n,i) for i,j in p]


def high(v,n):
    assert n%3==0
    for p in permutations(range(3)):
        yield {(i,j):n*n*p[(i+j)%3]+i*n+j for i,j in v}


def check(n,kind):
    v,t = grid(n)
    tab = [Counter() for _ in t]
    event = Counter()
    total = 0
    for val in kind(v,n):
        assert len(set(val.values()))==len(v)
        total += 1
        for f,c in zip(t,tab):
            c[ranks(f,val)]+=1
        h = indices(v,t,val)
        event[h[(0,0)]] += 1
        assert sum(h.values())==0
        assert sum(x*x for x in h.values())==(4 if kind==low else 2*n*n)
    assert all(len(c)==6 and set(c.values())=={total//6} for c in tab)
    return total,event

def local_law(n,kind):
    v,_=grid(n)
    counts=Counter()
    # Across the common diagonal joining A and B
    A,B,C,D=(0,0),(1,1),(1,0),(0,1)
    for val in kind(v,n):
        order=lambda c: (int(val[c]>val[A])+int(val[c]>val[B]))
        counts[(order(C),order(D))]+=1
    return Fraction(sum(c for (i,j),c in counts.items() if i!=j),sum(counts.values()))


def iid(d):
    tally=Counter()
    for p in permutations(range(d+1)):
        z = [p[0]>p[i] for i in range(1,d+1)]
        m = sum(z[i]!=z[(i+1)%d] for i in range(d))
        tally[1-m//2]+=1
    e = Fraction(sum(a*b for a,b in tally.items()),factorial(d+1))
    e2 = Fraction(sum(a*a*b for a,b in tally.items()),factorial(d+1))
    assert e==Fraction(6-d,6)
    assert e2==Fraction(d*d-8*d+30,30)
    print('degree',d,'mean',str(e),'second',str(e2),'variance',str(e2-e*e))


if __name__=='__main__':
    for n in (3,6,9,12):
        for kind in (low,high):
            N,c = check(n,kind)
            gap=local_law(n,kind)
            assert (gap>0)==(kind==low)
            print('size',n,'law',kind.__name__,'orders',N,'Q1',4 if kind==low else 2*n*n,
                  'star',sorted(c.items()),'two-face difference',str(gap))
    for d in range(3,9):
        iid(d)
