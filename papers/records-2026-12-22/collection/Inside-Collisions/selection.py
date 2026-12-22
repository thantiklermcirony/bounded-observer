"""Exact finite checks of the update, equilibrium, closure and branching."""
from fractions import Fraction as F
from itertools import product, permutations
from math import comb
from collections import defaultdict

pairs=list(product(range(2),repeat=2))
def even(x):return x[0]==x[1]
def G(x,y,c):
    if not even(y):return x,y
    if even(x):return y,x
    return (x[::-1] if c else x),y
def rival(x,y,c):
    return (y,x) if even(x)==even(y) else (x,y)

def test(b,gate):
    v=1-2*b
    a=1-b
    prob={x:b**sum(x)*a**(2-sum(x)) for x in pairs}
    T={x:{y:F(0) for y in pairs} for x in pairs}
    for x,y,c in product(pairs,pairs,(0,1)):
        u,w=gate(x,y,c)
        assert gate(u,w,c)==(x,y)
        assert sum(x+y)==sum(u+w) and even(x)==even(u) and even(y)==even(w)
        T[x][u]+=prob[y]/2
    for x,y in product(pairs,repeat=2):
        assert prob[x]*T[x][y]==prob[y]*T[y][x]
    s=a*a+b*b
    flux=[1-T[x][x] for x in pairs]
    h=s/2 if gate==G else b*a
    assert flux==[b*b,h,h,a*a]
    changes={-1:F(0),1:F(0)}
    for l,x,r in product((-1,1),repeat=3):
        d=-2*x*(1-T[(l!=x,x!=r)][(l!=x,x!=r)])
        changes[l*x*r]+=d/4
        pred=v*(l+r)/2-(s+2*h)*x/2-(s-2*h)*l*x*r/2
        assert pred==d
    assert changes[1]-changes[-1]==2*h-s
    return changes[1]-changes[-1]

# Enumerate ALL deterministic weight and target-parity preserving permutations.
# Only the numbers of flips from each incoming target pair enter the reduced law.
parts=defaultdict(list)
for x,y in product(pairs,repeat=2):
    parts[(sum(x+y),even(x))].append((x,y))
count=0
patterns=set()
for blocks in product(*[list(permutations(states)) for states in parts.values()]):
    gate={u:v for rows,cols in zip(parts.values(),blocks) for u,v in zip(rows,cols)}
    c=lambda x,j:sum(gate[x,y][0]!=x for y in pairs if sum(y)==j)
    t=c((0,0),2)
    assert t==c((1,1),0)
    odd=tuple(c((0,1),j) for j in range(3))
    assert odd==tuple(c((1,0),j) for j in range(3))
    patterns.add((t,*odd))
    count+=1
assert count==768 and len(patterns)==24
print(count,'energy and parity preserving permutations;',len(patterns),'population patterns')
print('t=1 and exact closure for all biases without auxiliary randomness:',sum(
    t==1 and 2*i==1 and j==0 and 2*h==1 for t,i,j,h in patterns))
for n in (2,3,4,10):
    b=F(1,4*n*(n+1)+2)
    v=1-2*b
    assert test(b,G)==0 and test(b,rival)==-v*v
    s=(1-b)**2+b*b
    assert not any(t and 2*(i*(1-b)**2+j*b*(1-b)+h*b*b)==s for t,i,j,h in patterns)
    print('sizes',n,n+1,'b',b,'speed',s,'hidden triple response difference',v*v)

# Equal-strength star. Opposite triple parity masks all first and second moments.
for v in (F(1,5), F(3,5), F(24,25)):
    ratio=(1+v)/(1-v)
    mean=defaultdict(F)
    signs=list(product((-1,1),repeat=3))
    for l,x,r in signs:
        odds=ratio**(l+x+r)
        mean[l*x*r]+=(odds-1)/(odds+1)/4
    assert mean[1]==-2*v**3/(1+3*v*v)==-mean[-1]
    print('degree 3, v',v,'mean given positive triple',mean[1])

# Universal obstruction on two environment faces with a genuine third neighbour.
odds=(F(1,4),F(2,3),F(2),F(4),F(11))
f=lambda z:(z-1)/(z+1)
def diff(z,A,B):return f(z*A*B)-f(z*A)-f(z*B)+f(z)
for z,A,B,C in product(odds,repeat=4):
    assert (diff(z,A,B)==0)==(z*z*A*B==1)
    assert diff(z,A,B) or diff(z*C,A,B)
print('Two-face obstruction:',len(odds)**4,'rational trials')
