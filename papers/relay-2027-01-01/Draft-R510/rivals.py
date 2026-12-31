"""Exact finite counterexamples for R510. Python 3.10+."""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise SystemExit("Enable assertions.")


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def scale(s,a):
    return tuple(s*x for x in a)


def sub(a,b):
    return add(a,scale(-1,b))


def det(A):
    if len(A) == 1:
        return A[0][0]
    return sum((-1)**k * a * det([row[:k]+row[k+1:] for row in A[1:]])
               for k,a in enumerate(A[0]))


def fmt(a):
    return '('+', '.join(map(str,a))+')'


def check(label,states,t,j,coords,expected,reset=False):
    n = len(states)
    assert all(t(x)==1 for x in states)
    assert [coords(x) for x in states] == [tuple(int(i==k) for i in range(n)) for k in range(n)]
    g = lambda a,b: t(j(a,b))
    gram = [[g(a,b) for b in states] for a in states]
    minors = [det([row[:i] for row in gram[:i]]) for i in range(1,n+1)]
    assert (minors[-1]==0) == (label == "Hidden difference")
    invariant = all(g(j(a,b),c)==g(a,j(b,c)) for a,b,c in product(states,repeat=3))
    for a,b in product(states,repeat=2):
        assert j(a,b)==j(b,a)
        ignored = (F(1),F(0),F(0)) if reset else scale(F(1,2),add(a,b))
        branches = [scale(F(1,2),add(ignored,scale(s,j(a,b)))) for s in (1,-1)]
        assert all(min(coords(z))>=0 for z in branches)
        assert sum(t(z) for z in branches)==1
    split = all(all(c==0 for k,c in enumerate(coords(j(a,a))) if k!=i)
                for i,a in enumerate(states))
    flags = (all(m>0 for m in minors),invariant,split)
    assert flags == expected
    for i,k in product(range(n),repeat=2):
        x = add(states[i],scale(2,states[k]))
        x = scale(F(1,3),x)
        for l,y in enumerate(states):
            d = sub(j(j(x,x),j(x,y)),j(x,j(j(x,x),y)))
            if any(d):
                print(label)
                print('  positive definite, invariant, face condition:',*flags)
                print('  leading minors',fmt(minors))
                print(f'  x=(v{i}+2v{k})/3, y=v{l}. Jordan difference {fmt(d)}')
                return
    raise AssertionError('missing witness')


a,b = (F(1),F(0)),(F(0),F(1))


def table(c,d,u,v):
    def j(x,y):
        h = x[0]*y[1]+x[1]*y[0]
        return c*x[0]*y[0]+u*h,d*x[1]*y[1]+v*h
    return j


check('Reordering a triple matters',[a,b],sum,table(1,1,F(1,4),F(1,4)),
      tuple,(True,False,True))
check('Hidden difference',[a,b],sum,table(F(1,2),F(1,2),F(1,8),F(3,8)),
      tuple,(False,True,True))


def strange(r,s):
    a,x,y = r
    b,u,v = s
    return scale(F(1,16),(a*b+x*u+y*v,a*u+b*x+(x*v+y*u)/2,a*v+b*y+x*u/2))


def coords(r):
    a,x,y = r
    w = (a-x-y)/3
    return w+x,w+y,w


rays = [tuple(map(F,r)) for r in [(1,1,0),(1,0,1),(1,-1,-1)]]
check('Ignoring the sign resets the record',rays,lambda x:x[0],strange,coords,
      (True,True,False),True)
print('All three instruments are positive on every generating pair and normalized.')
print('Each has a nonzero Jordan difference. All comparisons are exact.')
