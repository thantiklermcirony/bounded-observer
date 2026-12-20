"""Which single binary measurement best separates two equally likely candidates?
Three prespecified example readouts for a teaching comparison, chosen after analysis.
These are exact likelihoods from known models. This does not benchmark any AI.
"""
from echo import graph,Walk,A,B,cut
from recover import inputs
from fractions import Fraction as F
from itertools import combinations
import csv, sys

def example(altered):
    e=[(0,1),(0,2)]+[(1,x) for x in range(3,7)]+[(2,x) for x in range(5,9)]
    if altered:e.extend([(3,6),(5,8)])
    n=9
    for v in range(3,9):
        for _ in range((5 if v==6 and altered else 3)-sum(v in a for a in e)):
            e.append((v,n))
            n+=1
    return Walk(e,n=n)

def read(w,root):
    p=list(w.pair(root,5))[-1]
    a=list(w.single(root,6))[-1]
    # Doors 0 and 1 connect to actual neighbours. Door 2 is the first wall.
    return {'return both at 5':p[0]**2,
            'left and first wall at 5':p[1]**2,
            'uniform single at 6':a**2}

def main():
    w=Walk(graph())
    c,d=example(False),example(True)
    assert (len(cut(c.edges,0)),len(cut(d.edges,0)))==(10,8)
    assert inputs(c,0)==inputs(d,0)
    assert all(list(c.single(0,5,j))==list(d.single(0,5,j)) for j in range(5))
    for start in combinations(range(5),2):
        assert list(c.pair(0,4,start))==list(d.pair(0,4,start))
    rows=[('A vs B',read(w,A),read(w,B)),('10 vs 8',read(c,0),read(d,0))]
    for name,l,r in rows:
        print(name)
        for action in l:
            print(' ',action, l[action],r[action],'percentage points',float(100*abs(l[action]-r[action])))
        for budget in (5,6):
            gaps={k:abs(l[k]-r[k]) for k in l if int(k[-1])<=budget}
            best=max(gaps,key=gaps.get)
            if gaps[best]==0:print(' No information for this menu.'); continue
            print(' Best by one-trial probability separation at tick limit',budget,':',best)
            print(' Optimal chance of a correct choice from that single event',float((1+gaps[best])/2))
    assert list(c.single(0,6))[-1]==F(4205,15625)
    assert list(d.single(0,6))[-1]==F(4717,15625)
    assert list(c.pair(0,5))[-1][1]==-F(29696,390625)
    assert list(d.pair(0,5))[-1][1]==-F(29952,390625)
if __name__=='__main__': main()
