"""Finite exhaustive controls for the two-histogram comparison."""
from paired import analyse,exponents,bounds,positive,qualifies,read
from fractions import Fraction as F
from itertools import product
from copy import deepcopy
from pathlib import Path
def evidence(r):
    a,b=r
    return F(3**a,2**b)
def table(n):
    options={}
    for c in range(n+1):
        for p in range(n-c+1):
            for q in range(n-c-p+1):
                options.setdefault((c+p,c+q),[]).append((p,q))
    assert len(options)==(n+1)**2
    for (k,l),L in options.items():
        smallest=min(F(3**p,2**(p+q)) for p,q in L)
        assert evidence(exponents(n,k,l))==smallest
        assert set(p+q for p,q in L)==set(range(bounds(n,k,l)[0],bounds(n,k,l)[1]+1,2))
        for p,q in L:
            assert exponents(n,k,l,p+q)==(p,p+q)
    return sum(map(len,options.values()))
print("Feasible joint tables through 36 pairs:",sum(table(n) for n in range(1,37)))
# Same raw histograms, one passes the threshold and the other does not.
n,k,l=64,40,28
for m in [12,60]:
    a,b=exponents(n,k,l,m)
    print("64 pairs, positive counts 40 and 28, discordant",m,
          "e-value %.10g"%float(evidence((a,b))),"crossing at endpoint",qualifies(a,b))
assert qualifies(*exponents(n,k,l,12)) and not qualifies(*exponents(n,k,l,60))
assert not qualifies(*exponents(n,k,l))
assert sum(positive(f'{x:08b}') for x in range(256))==136
# Reasonable variations of a larger family of data-generating laws.
# Under any history and any discordance rate q the fair conditional sign is worst.
from collections import defaultdict
def null(mode):
    cur={(0,0):F(1)}
    stopped=F(0)
    for t in range(1,41):
        after=defaultdict(F)
        for (u,m),p in cur.items():
            q=[F(1),F(1,4),F((t+2*u+3*m)%5,4)][mode]
            for s,r,f in [(0,0,1-q),(1,1,q/2),(0,1,q/2)]:
                if qualifies(u+s,m+r):stopped+=p*f
                else:after[u+s,m+r]+=p*f
        cur=after
    assert stopped+sum(cur.values())==1 and stopped<=F(1,100)
    print("Null schedule",mode,"crossing by 40 = %.9f"%float(stopped))
for i in range(3):null(i)
for name in ['ibm_heron','quantinuum']:
    src=Path(__file__).resolve().parent
    o=read(src/(name+'_observations.json'))
    assert analyse(o)==read(src/(name+'_decision.json'))
    for j in range(8):
        t=deepcopy(o)
        if j==0:t['preassigned_pairs']=False
        if j==1:t['ordered_blocks']=False
        if j==2:t['blocks'][1]['disagree']=17
        if j==3:t['blocks'][3]['pairs']=0
        if j==4:t['blocks'][0]['precursor']={'00':16}
        if j==5:t['all_shots_included']=False
        if j==6:t['blocks']=t['blocks'][1:]
        if j==7:t['blocks'][0]['vacuum']={'00000000':16.}
        try:analyse(t)
        except ValueError:continue
        raise AssertionError(j)
print("Exact report replay, 16 invalid data cases rejected, both files local simulations")

for name in ['ibm_heron','quantinuum']:
    o=read(src/(name+'_observations.json'))
    t=deepcopy(o)
    for b in t['blocks']:b.pop('disagree')
    assert analyse(t)['first_crossing_pairs']==analyse(o)['first_crossing_without_disagreements']
    t=deepcopy(o)
    for b in t['blocks'][::2]:b.pop('disagree')
    assert analyse(o)['endpoint_log10_lower_bound']>=analyse(t)['endpoint_log10_lower_bound']>=analyse(t)['ordered_blocks_endpoint_log10_lower_bound']
try:exponents(16,8,8,1)
except ValueError:pass
else:raise AssertionError('parity')
t=deepcopy(o)
t['total_pairs']=24
t['blocks']=[{'index':i,'pairs':12,'vacuum':{x:12},'precursor':{y:12}} for i,x,y in [(1,'00000000','00000011'),(2,'00000011','00000000')]]
assert analyse(t)['first_crossing_pairs']==12 and analyse(t)['endpoint_log10_lower_bound']<0
print("Missing and mixed disagreements, parity check and crossing followed by reversal passed")
