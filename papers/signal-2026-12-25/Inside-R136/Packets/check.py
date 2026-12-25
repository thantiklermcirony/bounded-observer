"""Conserving finite implementation of all length-four tests.
The hard-coded spectrum is a witness to consistency, not its derivation.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter

H=4
m=6**H
budget=3**H*m
labels={(i,j) for i in range(-H,H+1) for j in range(-H,H+1) if abs(i)+abs(j)<=H}
def charges(label):
    i,j=label
    a=F(2)**i*F(3)**j
    return m*a,m/a
def state(label):
    r,l=charges(label)
    return label,budget-r,budget-l
def check(z):
    (i,j),u,v=z
    r,l=charges((i,j))
    assert (i,j) in labels and r+u==l+v==budget
    assert all(x>=0 and x.denominator==1 for x in (r,l,u,v))
    assert r+l>=2*m
def flip(z):
    (i,j),u,v=z
    return (-i,-j),v,u
def apply(z,a):
    (i,j),u,v=z
    i,j=(j,i) if abs(a)==3 else (i,j)
    size=H-abs(j)
    i=(i+size+(1 if a>0 else -1))%(2*size+1)-size
    label=(j,i) if abs(a)==3 else (i,j)
    return state(label)
def gain(a):
    return F(a) if a>0 else F(1,-a)
def law(z,a):
    r,l=charges(z[0])
    t=gain(a)
    return t*r,l/t
states={state(k) for k in labels}
letters=(2,-2,3,-3)
for a in letters:
    assert {apply(z,a) for z in states}==states
    for z in states:
        check(z)
        assert apply(apply(z,a),-a)==z and flip(apply(flip(z),a))==apply(z,-a)
print('Body + two reserves, fixed sector size',len(states),'units per reserve at empty body',budget)
print('Kinetic zero at rest, scale',2*m)
count=Counter()
used=set()
for word in product(letters,repeat=H+1):
    z=state((0,0))
    for i,a in enumerate(word,1):
        y=apply(z,a)
        check(y)
        if i<=H:
            assert charges(y[0])==law(z,a)
            used.add((z[0],a))
        if i==H+1 and charges(y[0])!=law(z,a): count[a]+=1
        z=y
print(len(used),'distinct interior transitions. All',4**H,'four-letter launches and their prefixes pass.')
print('Fifth moves where the predicted response fails among',4**(H+1),'words:',sum(count.values()))
z=state((H,0))
print('Fifth x2 from x16. Expected',*law(z,2),'actual',*charges(apply(z,2)[0]))
# Check transformed packets on a spanning tree and a counterexample after one cut.
interior=[(i,j) for i,j in labels if abs(i)+abs(j)<H]
def parent(i,j):
    if i:return (i-(1 if i>0 else -1),j)
    return (0,j-(1 if j>0 else -1))
edges=[(parent(i,j),(i,j)) for i,j in sorted(interior) if i or j]
def defect(x,y,a):
    return tuple(v-u for u,v in zip(charges(apply(state(x),a)[0]),charges(apply(state(y),a)[0])))
def verifyedge(x,y,a):
    return defect(x,y,a)==tuple(v-u for u,v in zip(law(state(x),a),law(state(y),a)))
for x,y in edges:
    for a in letters:assert verifyedge(x,y,a)
# A systematic bias on just the positive horizontal subtree.
def biased(label):
    i,j=label
    r,l=charges(apply(state(label),2)[0])
    return r+(i>0 and j==0),l
misses=[]
for x,y in edges:
    if tuple(j-i for i,j in zip(biased(x),biased(y)))!=defect(x,y,2): misses.append((x,y))
assert misses==[((0,0),(1,0))]
print('Transfer tree checks',len(edges)*4,'one cut hides an offset at three labels. Missing edge:',misses[0])
