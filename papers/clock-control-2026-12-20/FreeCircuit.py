"""Exact arithmetic checks for FreeCircuit.md. Standard library only."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import permutations

O = (0,)*4
e = [tuple(int(a == b) for b in range(4)) for a in range(4)]
S = (1,)*4
def mono(v, coefficient=1):
    return {v:Q(coefficient)}

def add(*args):
    p = defaultdict(Q)
    for arg in args:
        for v,a in arg.items():
            p[v] += a
    return {k:x for k,x in p.items() if x}

def mul(f,g):
    return add(*(mono(tuple(a+b for a,b in zip(v,w)),c*d)
                 for v,c in f.items() for w,d in g.items()))

def sq(f):
    return mul(f,f)

def neg(v):
    return tuple(-x for x in v)

def diff(v):
    return add(mono(v),mono(neg(v)),mono(O,-2))

def full(delta):
    B = mul(mono(O,Q(1,4)),add(*(diff(i) for i in e[1:])))
    return add(diff(e[0]),mul(B,add(mono(O,-1),mul(mono(O,-delta),diff(S)))))

def rank(f,g):
    heights = [sum(a*b for a,b in zip(v,g)) for v in f]
    return max(heights),heights.count(max(heights))

def clocks(delta):
    f=full(delta)
    def primitive(r):
        from math import gcd
        n=gcd(*r)
        return tuple(i//n for i in r)
    all_rows={primitive((6*n,5*(2*i-n),5*(2*j-n),5*(n-2*i-2*j)))
              for n in range(1,13) for i in range(n+1) for j in range(n-i+1)}
    counts=[0,0]
    for row in all_rows:
        a=row[0]
        boundary=any(6*x==-5*a for x in row[1:])
        counts[int(boundary)]+=1
        hi,m=rank(f,row)
        lo,q=rank(f,neg(row))
        assert hi==lo==a and m==q
        assert (m>1)==bool(boundary and delta)
    assert rank(f,(18,-5,-5,-5))==(18,1)
    print("Interior and boundary blended clocks:",*counts,"equal-weight scalar update width 36.")

def paired_ranks(delta):
    f = full(delta)
    rows = [(6,)+tuple(5 if j==i else -5 for j in range(3)) for i in range(3)]
    def grades(v):
        return tuple(sum(a*b for a,b in zip(v,g)) for g in rows)
    def sub(a,b):
        return tuple(x-y for x,y in zip(a,b))
    edges = {sub(e[0],v):-a/f[e[0]] for v,a in f.items() if v!=e[0]}
    cost = {v:sum(grades(v)) for v in edges}
    assert all(min(grades(v))>=0 and cost[v]>0 for v in edges)
    rays = []
    for k in range(3):
        tied = {v:a for v,a in edges.items()
                if all(x==0 for j,x in enumerate(grades(v)) if j!=k)}
        d = sub(e[0],sub(S,e[k+1]))
        assert tied==({d:delta/4} if delta else {})
        assert grades(d)[k]==10
        rays.append(d)
    # Evaluate all outgoing paths in increasing sum of ranks.
    layers = [defaultdict(Q) for _ in range(41)]
    layers[0][O] = Q(1)
    for n,layer in enumerate(layers):
        for v,weight in edges.items():
            idx=n+cost[v]
            if idx>=len(layers):continue
            for x,a in layer.items():
                if a:
                    layers[idx][sub(x,neg(v))]+=weight*a
    for d in rays:
        for m in range(5):
            point=tuple(x*m for x in d)
            assert layers[10*m].get(point,0)==(delta/4)**m
    print("All links weakly increasing. Pair rays through total rank 40:",
          " ".join(str((delta/4)**m) for m in range(5)))

def check(delta):
    paired_ranks(delta)
    clocks(delta)
    f = full(delta)
    assert rank(f,e[0]) == (1,8) if delta else rank(f,e[0]) == (1,1)
    for signs in set(permutations((5,-5,-5))):
        assert rank(f,(6,*signs)) == (6,4 if delta else 1)
    for g in ((3,-1,-1,-1),(-3,1,1,1)):
        assert rank(f,g) == (3,1)
    A,C,E = (add(*(mono((0,v[1],0,0),c) for v,c in f.items() if v[0]==j))
             for j in (1,0,-1))
    discriminant = add(sq(C),mul(mono(O,-4),mul(A,E)))
    b = Q(1,4)
    D = diff(e[1])
    m = b*(1-4*delta)+4*delta
    assert m < 1
    assert discriminant == mul(mono(O,b),mul(D,add(mono(O,4),mul(mono(O,m),D))))
    if delta:
        assert len(A)>1 and len(E)>1 and delta*b != Q(1,4)
    print('delta',delta,'extreme counts (tick, surviving, tilted)',
          *(rank(f,g)[1] for g in (e[0],(6,5,-5,-5),(3,-1,-1,-1))),
          'axial discriminant parameter',m)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions.')
    for delta in [Q(0),-Q(1,24),-Q(1,16),Q(1,16)]:check(delta)
