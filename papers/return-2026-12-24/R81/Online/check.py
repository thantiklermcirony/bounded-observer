"""Exact online memory budget with and without controls from earlier archived letters."""
from fractions import Fraction as Q
from math import comb
from itertools import product
from collections import defaultdict
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"Together"))
from audit import keys,spectrum
if not __debug__:
    raise RuntimeError('Enable assertions')

def ranked(top,more):
    return sorted((u*v for u in top for v in more),reverse=True)

def small(rows,cap):
    # Independent full-spectrum recursion with m=3, g0=1,g1=6, g2 either 15 or 18.
    m=len(rows)
    prior=[Q(1)]
    for g in [6,cap]:
        pieces=[ranked(prior,[v/m for v in row]*m)[:g] for row in rows]
        prior=list(map(sum,zip(*pieces,strict=True)))
    blind=sum(prior)
    informed=sum(sum(ranked(p,[v/9 for v in q]*9)[:cap]) for p in rows for q in rows)
    assert (blind,informed)=={15:(Q(17,27),Q(35,54)),18:(Q(13,18),Q(3,4))}[cap]
    return blind,informed

def evaluate(rows,n,room):
    # Only two spectral groups matter because capacities never fall below two groups
    # before the last letter, and only a fraction of the second fits at the end.
    assert 1<=room<=2
    S=sum(x[0] for x in rows)
    A,B=Q(1),Q(0)
    reward=defaultdict(int)
    for row in rows:
        assert row[0]>0 and row[0]>=row[1]>=0
        reward[row[1]/row[0]]+=row[0]/S
    v=Q(0)
    for k in range(n):
        A,B=S*A,sum(max(row[0]*B,row[1]*A) for row in rows)
        v=sum(p*max(r,v) for r,p in reward.items())
        assert B==v*A and A==S**(k+1)
    total=best=Q(0)
    for r,p in sorted(reward.items()):
        best+=r*((total+p)**n-total**n)
        total+=p
    assert total==1 and v<=best<=1
    return A+(room-1)*B,A*(1+(room-1)*best)

def main():
    rows=[[Q(a,12),Q(b,12)] for a,b in [(2,0),(4,2),(2,2)]]
    for cap in [15,18]:
        u,v=small(rows,cap)
        assert (u,v)==evaluate(rows,2,Q(cap,9))
        print('Two-round shell %d. Sealed %s. Earlier label accessible %s.'%(cap,u,v))
    m,N,n=192,1417,14
    c=[Q(comb(N,i+1),N*m**i) for i in range(1,n+1)]
    assert min(c[:-1])>=2 and 1<c[-1]<2
    print('Smallest capacity before last round %.12f groups. Last %.12f.'%(float(min(c[:-1])),float(c[-1])))
    enclosures=[spectrum(a[0],b[0],0 if c<3 else 2,c%3,t)
        for a,b,c,t in product(keys,keys,range(6),[1,-1])]
    low,high=[evaluate(list(rows),n,c[-1]) for rows in zip(*enclosures,strict=True)]
    assert Q('3.229919003122e-7')<low[0]<=high[0]<Q('3.229919003123e-7')
    assert Q('3.230278639595e-7')<low[1]<=high[1]<Q('3.230278639596e-7')
    assert low[1]>high[0]
    for name,a,b in zip(['Sealed','Accessible'],low,high):
        print('%s. Probability %.14g, interval width below %.2g.'%(name,float(a),float(b-a)*1.1))
    print('The independent optimum with the earlier records readable is strictly larger.')

if __name__=='__main__':
    main()
