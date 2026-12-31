"""Two-spacing construction and all single-spacing resonances for four sites."""
from fractions import Fraction as F
from math import sqrt,pi,cos,sin
import numpy as np

a=(5-sqrt(5))/20
b=.5-a
A=np.array([2*a,2*b])
B=A[::-1]
assert np.allclose(A.sum(),1)

def read(rows):
    pi0=rows.sum(axis=1)
    assert np.isclose(pi0.sum(),1)
    value=sum(np.sqrt(np.convolve(prev,B)*np.convolve(curr,A)).sum()
              for prev,curr in zip(rows,rows[1:]))
    bound=np.sqrt(pi0[1:]*pi0[:-1]).sum()
    return value,bound

def exact(m):
    rows=[]
    for j in range(m):
        w=np.array([1.])
        for _ in range(m-1-j):w=np.convolve(w,A)
        for _ in range(j):w=np.convolve(w,B)
        rows.append(w*2*sin((j+1)*pi/(m+1))**2/(m+1))
    return np.array(rows)

print('Columns   levels   contrast     success')
rng=np.random.default_rng(490)
for m in range(1,33):
    rows=exact(m)
    d,bd=read(rows)
    high=cos(pi/(m+1))
    assert abs(d-bd)<1e-12 and abs(d-high)<1e-12
    assert np.count_nonzero(rows)==m*m
    if m in [1,2,4,8,10,11,16,32]:
        print('%5d %9d    %.8f   %.8f'%(m,m*m,d,(1+d)/2))
    for _ in range(20):
        R=rng.random((m,m+1))**2
        R[rng.random(R.shape)<.25]=0
        if not R.sum():continue
        h,t=read(R/R.sum())
        assert h<=t+1e-12 and t<=high+1e-12
assert cos(pi/11)<.96<cos(pi/12)
# An easy counterexample to the stronger claim that *98%* needs 121 states.
rows=exact(11)
for cap in range(1,12):
    short=rows.copy()
    for col in short:
        col[np.argsort(col)[:11-cap]]=0
    val,_=read(short/short.sum())
    if val>=.96:
        print('Keep',cap,'largest weights per column. Levels',np.count_nonzero(short),'success %.8f'%((1+val)/2))
        assert val<cos(pi/12) and cap<11
        break
else: raise AssertionError
# Characterize resonances by rational lines on the gap lattice.
points=[(0,0),(1,0),(0,1),(1,1)]
p=np.array([a,b,b,a])
z=np.array([-a,b,-b,a])
for j,k in [(1,0),(0,1),(1,1),(-1,1),(2,1)]:
    bins={}
    for i,(x,y) in enumerate(points):
        bins.setdefault(F(j*y-k*x),[]).append(i)
    limit=sum(sqrt(max(0,p[T].sum()**2-z[T].sum()**2)) for T in bins.values())
    assert limit<=2/sqrt(5)+1e-12
    print('Resonance direction',j,k,'ceiling %.8f'%limit)
print('Sufficient construction checked through 32 columns. Minimal saturation count uses the written proof.')
