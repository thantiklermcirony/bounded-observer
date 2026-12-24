"""Reanalyse 72 distinct circuits per delay. Exact lower enclosures by integer inertia."""
from pathlib import Path
import runpy
import math
from fractions import Fraction as F
import numpy as np
if not __debug__: raise RuntimeError('Enable assertions')
src=runpy.run_path(str(Path(__file__).resolve().parents[1]/'Hardware/check.py'))
records=src['load']()
fid=src['F']
N=1024
r=12
k=6
D=(r-1)*(k-3)
M=10000

def below(A):
    # Count strictly negative pivots. Fraction-free elimination of a symmetric
    # matrix. Reject a singular leading minor and have the caller try another cut.
    last=1
    count=0
    while len(A):
        p=A[0][0]
        if not p:return None
        count+=p*last<0
        updated=[]
        for i in range(1,len(A)):
            line=[]
            for j in range(1,len(A)):
                v,w=divmod(p*A[i][j]-A[i][0]*A[0][j],last)
                assert w==0
                line.append(v)
            updated.append(line)
        last=p
        A=updated
    return count

def bounds(data):
    keys=[[x+g+y for y in fid] for g in ('Gi','Iz') for x in fid]
    assert len({word for a in keys for word in a})==72
    X=np.array([[data[word] for word in line] for line in keys],dtype=np.int64)
    # 4*N times the centered Gram matrix with denominator r*N
    T=(4*(X.T@(r*np.eye(r,dtype=np.int64)-1)@X))
    den=r*N
    estimates=np.linalg.eigvalsh(T/den)
    def count(t):
        A=(M*T-t*den*np.eye(k,dtype=np.int64)).tolist()
        return below(A)
    lo=hi=0
    for j,value in enumerate(estimates[:3]):
        v=int(math.floor(value*M))
        for inc in range(4):
            l,h=v-inc,v+1+inc
            a,b=count(l),count(h)
            if a is not None and a<=j and b is not None and b>j:
                break
        else: raise AssertionError("Change enclosure.")
        lo+=l
        hi+=h
    return lo,hi

# Threshold 84. E exp(lambda*norm^2/2) <= (1-lambda)^(-33/2).
# lambda=1-D/84, so squared family risk <= 39^2 (84/D)^D exp(D-84)
exp_lower=sum(F((84-D)**i,math.factorial(i)) for i in range(120))
assert len(records)**2*F(84,D)**D/exp_lower<F(1,500)**2
print('39 delays, 72 distinct circuits each. Union bound < 0.002.')
print('ns   scaled residual squared (enclosure)    true RMS floor (percent)')
rejected=[]
for t,data in sorted(records.items()):
    lo,hi=bounds(data)
    assert not lo<=84*M<=hi
    if lo>84*M:rejected.append(t)
    # Certified rounded-down percentages to .001 percentage point.
    unit=100000
    b=math.sqrt(lo/M)-math.sqrt(84)
    ppm=max(0,math.floor(unit*b/math.sqrt(4*N*r*k)))
    if ppm>0:
        # lo/M > (sqrt(84)+sqrt(4*N*r*k)*ppm/unit)^2
        q=F(4*N*r*k*ppm**2,unit**2)
        a=F(lo,M)-84-q
        assert a>0 and a*a>4*84*q
    print(f'{t:4d}   [{lo/M:9.4f}, {hi/M:9.4f}]       {ppm/1000:6.3f}')
    if t==500: assert ppm>6300
assert rejected==list(range(500,861,40))
print('At least 5 linear coordinates under common trace and a fixed readout:',rejected)
print('Failure to exceed 84 does not prove compatibility.')
