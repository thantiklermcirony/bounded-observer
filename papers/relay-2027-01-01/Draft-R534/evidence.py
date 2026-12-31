"""One coherent decision, using all 16 cells of Joint.md. No data or random draws.
The accepted mass is bounded below with integers. Floating point is for display only.
"""
from fractions import Fraction as F
from collections import defaultdict
import numpy as np
from joint import CELLS, P, Q, one_bit_tables

r=F(10,9)  # one gain of 26 points
points={F(1):0,r:26,F(5,6):-45,F(5,9):-146}
for w,h in points.items():
    assert r**h<=w**26
def score(i,j,y):
    p,q=P[i][j],Q[i][j]
    if not y:
        p,q=1-p,1-q
    if p==0:return F(0)
    return p/q

def check_cells():
    target=defaultdict(F)
    for i,j in CELLS:
        p=P[i][j]
        for y in (0,1):
            mass=p if y else 1-p
            if mass:target[points[score(i,j,y)]]+=mass/16
    assert target=={0:F(27,72),26:F(32,72),-45:F(12,72),-146:F(1,72)}
    vals=[sum(score(i,j,t[i][j]) for i,j in CELLS)/16 for t in one_bit_tables(4)]
    assert max(vals)==1 and len(vals)==1696 and vals.count(1)==3
    print('All 1696 pure tables have mean factor at most one. Three attain equality.')
    print('Points and ideal weights out of 72:',sorted((k,int(v*72)) for k,v in target.items()))

def lower():
    # Probability scaled by S. Contributions outside the represented band are dropped.
    S=10**17
    assert S*72<2**63
    start=9000
    a=np.zeros(24000,dtype=np.int64)
    a[start]=S
    cuts=[]
    for factor in (100,400,10000):
        k=0
        while r**k<factor**26:k+=1
        assert r**(k-1)<factor**26<=r**k
        cuts.append((factor,k))
    print('Inverse false-pass bounds and thresholds',cuts)
    for n in range(1,2305):
        b=27*a
        b[26:]+=32*a[:-26]
        b[:-45]+=12*a[45:]
        b[:-146]+=a[146:]
        a=b//72
        if n in (512,1000,1536,1792,2048,2304):
            for factor,k in cuts:
                t=int(a[start+k:].sum())
                assert t<=int(a.sum())<=S
                # Lower bound for the return probability on the ideal design, rounded down.
                low=t*t*10**8//(S*S)
                print(f'{n:4} rounds, inverse {factor:5}: lower {low//10**8}.{low%10**8:08d}')
                if n==2048 and factor==100:
                    assert low>95000000

if __name__=='__main__':
    check_cells()
    lower()
