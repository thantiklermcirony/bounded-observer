"""Joint energy and momentum tests, units c = hbar = 1."""
import numpy as np
from itertools import combinations
from math import sqrt,cos,pi
w=np.array([884,3094,4760,4250,2380,833,168,15])/16384
c=np.sqrt(w[:-1]*w[1:]);s=c.sum()
def near(x,y):assert np.allclose(x,y,rtol=1e-10,atol=1e-10)
def score(system,ref,weights):
    # Direct sector calculation of the trace norm of the neutral phase moment.
    rows={}
    amp=np.sqrt(2/(len(ref)+1))*np.sin((np.arange(len(ref))+1)*pi/(len(ref)+1))
    for j,P in enumerate(system):
        for r,Q in enumerate(ref):
            rows.setdefault(tuple(P+Q),[]).append((j,amp[r]))
    ts=0
    for lst in rows.values():
        M=np.zeros((len(lst),len(lst)))
        for i,(j,a) in enumerate(lst):
            for k,(l,b) in enumerate(lst):
                if l==j+1:M[k,i]=weights[j]*a*b
        ts+=np.linalg.svd(M,compute_uv=False).sum()
    return ts
# Integer 4-momentum labels using exact rational boosts (5,3,0,0)/4 etc.
for u in ([1,0,0,0],[5,3,0,0],[10,2,4,4],[13,0,-5,0],[5,0,0,-4]):
    u=np.array(u)
    den=round(sqrt(u[0]**2-u[1:]@u[1:]))
    assert den**2==u[0]**2-u[1:]@u[1:]
    P=np.outer(np.arange(2,10),u)
    v=u[1:]/u[0]
    near((P[:,0]-P[:,1:]@v)/den,np.arange(2,10)*sqrt(1-v@v))
    for D in range(2,15):near(score(P,np.outer(np.arange(1,D+1),u),c),s*cos(pi/(D+1)))
print('65 joint energy-momentum readouts attain the invariant sine ceiling.')
print('Dimension 7 optimum %.10f.'%(s*cos(pi/8)))
# Small finite reference supports, independent enumeration of all sorted scalar spectra.
for D in [3,4,5]:
    for P in combinations(range(7),4):
        hit=False
        for R in combinations(range(11),D):
            A=np.zeros((D,D))
            for j in np.diff(P):
                for k,x in enumerate(R):
                    if x+j in R:
                        l=R.index(x+j);A[k,l]+=1/6;A[l,k]+=1/6
            hit|=bool(np.linalg.eigvalsh(A)[-1]>=cos(pi/(D+1))-1e-9)
        assert hit==(len(set(np.diff(P)))==1)
print('Bound saturation selects equal steps on 105 small spectrum/size pairs.')
for v in np.linspace(-.93,.93,101):
    f=sqrt(1-v*v);q=v/f
    near(sqrt(1+q*q)-q*v,f)
    m=np.arange(2,10)
    p=m*q+.2*v;E=m/f+.1*v*v
    near(np.diff(E-v*p),np.full(7,f))
    near(np.diff(p),np.full(7,q))
    if abs(v)>.1:assert np.max(abs(E**2-p**2-m*m))>.001
print('101 phase slopes reconstructed. A common carrier shift passes all gap tests.')
