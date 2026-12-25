"""Offline IDA audit for one prespecified timing comparison. No device access."""
from fractions import Fraction as F
from itertools import product
from math import sqrt,log
from collections import defaultdict
from pathlib import Path
import csv,sys

FIELDS='group pick actual total yes missing'.split()

def audit(rows):
    # Integer group, early=1/late=0 recommendation and assignment,
    # number randomized, successes, unresolved in this cell.
    rows=list(rows)
    group=defaultdict(lambda:[0,0])
    cells=set()
    for g,p,a,n,y,m in rows:
        if any(type(i) is not int for i in (g,p,a,n,y,m)):
            raise ValueError('Use integer counts and codes.')
        if g<0 or p not in (0,1) or a not in (0,1) or min(y,m,n)<0 or y+m>n:
            raise ValueError('Impossible counts or codes.')
        if (g,p,a) in cells:
            raise ValueError('Repeated cell.')
        cells.add((g,p,a))
        group[g][0]+=n
        group[g][1]+=p*n
    if not group or any(n==0 for n,_ in group.values()):
        raise ValueError('At least one nonempty group required. Omit empty groups.')
    if len(cells)!=len(group)*4:
        raise ValueError('Supply all four cells per group, including zeros.')
    N=sum(n for n,_ in group.values())
    mid=lost=room=sq=F(0)
    for g,p,a,n,y,m in rows:
        t,k=group[g]
        w=F(p)-F(k,t)
        mid+=w*(2*a-1)*(2*y-(n-m))
        lost+=abs(w)*m
        room+=abs(w)*n
        sq+=w*w*n
    assert 2*sq==room and room<=F(N,2)
    lo,hi,cap=(mid-lost)/N,(mid+lost)/N,room/N
    assert -cap<=lo<=hi<=cap
    radius=sqrt(2*float(sq)*log(40))/N
    return N,cap,lo,hi,max(float(-cap),float(lo)-radius),min(float(cap),float(hi)+radius)

def load_counts(path):
    with Path(path).open('r',encoding='utf-8-sig',newline='') as f:
        tab=csv.reader(f)
        if next(tab,None)!=FIELDS:
            raise ValueError(','.join(FIELDS)+' header required.')
        return [tuple(map(int,row)) for row in tab]

def display(label,rows):
    n,cap,lo,hi,l,h=audit(rows)
    print(f'{label}: N={n}, ceiling={100*float(cap):.2f} pp, score [{100*float(lo):+.2f}, {100*float(hi):+.2f}], 95% [{100*l:+.2f}, {100*h:+.2f}] pp')

def examples():
    table=load_counts(Path(__file__).with_name('example.csv'))
    display('Synthetic match',table)
    display('Same readings, wrong time',[(g,p,1-a,n,y,m) for g,p,a,n,y,m in table])
    display('Outcome predicted, timing useless',[(g,p,a,n,n*p,0) for g,p,a,n,y,m in table])
    display('Always early',[(0,p,a,200*p,100*p,0) for p,a in product(range(2),repeat=2)])
    display('Unresolved',[(g,p,a,n,50,50) for g,p,a,n,y,m in table])
    display('Additional 400 failed readings',table+[(1,p,a,200*p,100*p,0) for p,a in product(range(2),repeat=2)])
    tests=0
    for q in product((0,1),repeat=3):
        w=[v-F(sum(q),3) for v in q]
        for ys in product(list(product((0,1),repeat=2)),repeat=3):
            target=sum(v*(e-l) for v,(l,e) in zip(w,ys))/3
            estimates=[]
            for coin in product((0,1),repeat=3):
                rows=[]
                for p,a in product(range(2),repeat=2):
                    s=[ys[i][a] for i in range(3) if q[i]==p and coin[i]==a]
                    rows.append((0,p,a,len(s),sum(s),0))
                _,cap,l,h,_,_=audit(rows)
                assert l==h and abs(target)<=cap
                estimates.append(l)
                tests+=1
            assert sum(estimates)/8==target
    for bad in [[],table[:-1],table+table,[(0,1,1,1,1,1)],[(0,2,1,1,0,0)]]:
        try: audit(bad)
        except ValueError: pass
        else: raise AssertionError(bad)
    print(tests,'assignments checked. All 512 exact expectation identities and 5 rejection cases passed.')

if __name__=='__main__':
    if len(sys.argv)==1: examples()
    elif len(sys.argv)==2: display('Entered counts',load_counts(sys.argv[1]))
    else: raise SystemExit('python check.py [counts.csv]')
