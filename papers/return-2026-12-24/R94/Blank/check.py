"""Variable empty-gate probes. Synthetic inputs only."""
import math
import numpy as np
rng=np.random.default_rng(9024)
def GR(p):
    # Unknown stable pair-count distribution, 3% independent nonblank background.
    return .97*(.21+.18*p+.31*p**3+.30*p**8)
def match(G,y,lo):
    hi=1.
    for _ in range(62):
        mid=(lo+hi)/2
        if G(mid*mid)<y:lo=mid
        else:hi=mid
    return ((lo+hi)/2)**2
count=0
for n in (2,4,8,14):
    for _ in range(11):
        z=rng.uniform(0,1,(n,n));P=(z+z.T)/(2*z.sum())
        for b in (0,.2,.7,.9):
            base=np.full(n,b,dtype=float)
            step=(1-b)/2
            A=step*np.eye(n)
            def read(a):return match(GR,GR(float(a@P@a)),b)
            Y=np.array([read(base+row) for row in A])
            est=np.array([[(read(base+A[i]+A[j])-Y[i]-Y[j]+read(base))/(2*step**2)
                for i in range(n)] for j in range(n)])
            assert abs(est-P).max()<1.e-11
            count+=1
print('PASS',count,'full symmetric tables via common attenuation matching')
def poisson(q,rate):
    return math.exp(rate*(q-1))
e=.8
a=1-e/3; b=a+e*e/12
gap=poisson(b,3)-poisson(a,3)
# Difference of 2 sample proportions. One-sided Hoeffding for thresholds gap/2.
n=math.ceil(4*math.log(100)/gap**2)
print('Poisson mean 3. Empty rates %.9f %.9f, gap %.9f, sufficient N each for 1%% sign error %d'%(poisson(a,3),poisson(b,3),gap,n))
def trial(L,detection):
    cells=rng.poisson(3,n)
    labels=np.repeat(np.arange(n),cells)
    event_indices=rng.integers(0,3,len(labels))
    photons=np.array(L)[event_indices]
    hit=np.any(rng.random(photons.shape)<np.array(detection)[photons],axis=1)
    return np.mean(np.bincount(labels[hit],minlength=n)==0)
laws=[[(0,2),(1,2),(1,3)],[(0,3),(1,1),(2,2)]]
for k,L in enumerate(laws):
    first=trial(L,[e,0,0,0]);second=trial(L,[e/2,0,0,e/2])
    print('synthetic',('A','B')[k], '%.6f %.6f'% (first,second))
    assert (second-first>gap/2)==bool(k)
assert abs(poisson(b,3)-poisson(a,3*(1-b)/(1-a)))<1e-14
print('Drift counterexample. A with 3 and %.6f exactly mimics B with 3 and 3.'%(3*(1-b)/(1-a)))
for k in (1,2,7,100):
    assert b**k>a**k
print('PASS direct photon sample, fixed count laws and exact drift check')

# Retrospective virtual threshold masks on already selected coincidences.
import gzip
from pathlib import Path
matrix=next((Path(__file__).resolve().parents[1]/'Camera').glob('*.txt.gz'))
with gzip.open(matrix,'rt') as fp:
    data=np.loadtxt(fp,delimiter=',')[1:,1:].astype(np.int64)
# Compress 800 time cells per side to 10 masks per side, without symmetrizing.
P=data.reshape(10,80,10,80).sum((1,3))/data.sum()
left=np.arange(10)<5
L=left@P@left
x=(left@P).sum()
y=(P@left).sum()
print('Early-only miss mask on both arms. Selected-pair blank %.9f, independent %.9f'%(L,x*y))
assert abs(x+y-2*L-0.860580236)<1.e-9
# Compress virtual records to a single probability query per mask for unknown common pair loading.
U=np.full(10,.3)
def forward(a,b):
    return GR(a@P@b)
def recover(a,b):
    l=.3;h=1.
    for _ in range(56):
        t=(l+h)/2
        if forward(t*np.ones(10),t*np.ones(10))<forward(a,b):l=t
        else:h=t
    return ((l+h)/2)**2
base=recover(U,U)
mask=U+.6*np.eye(10)
left=np.array([recover(r,U) for r in mask])
right=np.array([recover(U,r) for r in mask])
reconstructed=np.array([[(recover(r,c)-left[i]-right[j]+base)/.36 for j,c in enumerate(mask)] for i,r in enumerate(mask)])
err=abs(P-reconstructed).max()
assert err<1e-12
print('PASS 10 x 10 joint table reconstructed within 1e-12 from 121 exact virtual mask probabilities and a uniform scan')
