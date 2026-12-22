"""Finite clock-family preservation. Enumeration uses the actual eight energies."""
from fractions import Fraction as F
from itertools import product
from functools import reduce
from collections import Counter,defaultdict
import numpy as np

D=tuple(range(8))
E=[7*a+6*b+4*c for a,b,c in product((0,1),repeat=3)]
assert sorted(e%8 for e in E)==list(D)
def prefix(mask):
    h=1
    while h<8 and mask&h: h*=2
    return h
def law(k,m=3):
    u=1-F(1,2**k)
    return (1+sum(2**(j-1)*u**j for j in range(1,m+1)))/2**m
def facts(energies=E):
    sectors=defaultdict(list)
    for u,v in product(energies,repeat=2):
        sectors[u+v].append(v%8)
    print("Occupied totals:",len(sectors))
    tally=Counter()
    # 8 x r vectors in each energy sector, indexed by d.
    grams=[]
    for t,S in sectors.items():
        V=np.exp(-2j*np.pi/8*np.outer(S,D))/len(S)**.5
        G=V.conj().T@V
        free=sum(1<<j for j in range(3) if abs(G[0,1<<j])<1e-9)
        tally[free]+=len(S)
        grams.append((G,len(S),free))
    print('Zero masks by ordered energy pair:',sorted(tally.items()))
    return grams
def components(G):
    remain=set(D);ans=[]
    while remain:
        old=set()
        conn={next(iter(remain))}
        while conn!=old:
            old=conn.copy()
            conn|={i for i in remain for j in old if abs(G[i,j])>1e-9}
        remain-=conn
        ans.append(frozenset(conn))
    return set(ans)
if __name__=='__main__':
    grams=facts()
    same=collect=separate=0
    hist=Counter()
    for A,r,i in grams:
        same+=r*len(components(A))
        for B,t,j in grams:
            cells=components(A*B)
            h=prefix(i|j)
            assert cells=={frozenset(range(k,8,h)) for k in range(h)}
            hist[h]+=r*t
            collect+=r*t*len(cells)
            separate+=r*t*max(prefix(i),prefix(j))
    a,b,c=F(same,64*8),F(separate,64**2*8),F(collect,64**2*8)
    print('Energy levels',sorted(E))
    print('25 sectors, all 625 sector pairs checked by complex overlaps.')
    print('Joint remainder distribution',[(h,str(F(hist[h],64**2))) for h in sorted(hist)])
    print('One pair, separate records, full preservation optimum:',a,b,c)
    assert (a,b,c)==(F(5,16),F(57,128),F(71,128))
    # Compare a spectrum with unique digit totals and the same binary tick residues.
    clean=facts([a+6*b+20*c for a,b,c in product((0,1),repeat=3)])
    assert F(sum(r*t*len(components(A*B)) for A,r,i in clean for B,t,j in clean),64**2*8)==F(73,128)
    weights=Counter()
    for A,r,i in grams:weights[i]+=r
    dist={0:1}
    # Independently prepared common unknown offset. Direct union count.
    for k in range(1,6):
        exact=sum(prefix(reduce(int.__or__,masks)) for masks in product(D,repeat=k))
        assert F(exact,8**(k+1))==law(k)
        d=Counter()
        for i in dist:
            for j in weights:d[i|j]+=weights[j]*dist[i]
        dist=d
        score=F(sum(prefix(m)*n for m,n in d.items()),8*64**k)
        q=F(1,2)**k; r=F(9,16)**k; b=F(5,16)**k; c=F(3,16)**k
        formula=(1+(1-q)+2*(1-q-r+b)+4*(1-2*q-r+2*b+q*q-c))/8
        print('copies',k,'ratios 7,6,4:',score,'separated:',law(k))
        assert score==formula
    print('Upper-half oracle with independent flips at p=7/48:',F(1,2)-F(3,8)*F(7,48))
