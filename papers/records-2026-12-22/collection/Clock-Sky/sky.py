"""Secondary analysis. No quantum phase is observed by DESI."""
import numpy as np
from math import sqrt,asin,asinh
from pathlib import Path
import hashlib
from fractions import Fraction as F
base=Path(__file__).resolve().parent
for f,digest in [('mean','9ac154ab583ce759c0f7eef3c978c7c70a6ead2d18774caceadf1a350a640585'),
                 ('cov','252a143274c8a07c78694c119617d36594f6d7965d00319ca611c6ffb886e509')]:
    assert hashlib.sha256((base/(f+'.txt')).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==digest
data=[s.split() for s in (base/'mean.txt').read_text().splitlines() if not s.startswith('#')]
C=np.loadtxt(base/'cov.txt')
assert C.shape==(13,13) and np.array_equal(C.T,C) and min(np.linalg.eigvalsh(C))>0
dm={F(z):i for i,(z,v,q) in enumerate(data) if q=='DM_over_rs'}
dh={F(z):i for i,(z,v,q) in enumerate(data) if q=='DH_over_rs'}
keys=sorted(dm)
assert keys==sorted(dh) and len(keys)==6
mi=[dm[j] for j in keys];hi=[dh[j] for j in keys]
z=np.array(list(map(float,keys)))
v=np.array([float(row[1]) for row in data])
m=v[mi];h=v[hi];s=np.sqrt(C.diagonal()[hi])
assert np.array_equal(C[np.ix_(hi,hi)],np.diag(C.diagonal()[hi]))
def distance(m,k):
    if k==0:return m
    q=sqrt(abs(k));return np.array([(asin if k>0 else asinh)(q*d)/q for d in m])
def hat(j,k=0):
    a=np.zeros(6)
    a[:j+1:j]+=[1/(z[j]-z[0]),-1/(z[j]-z[0])]
    a[[j,5]]+=[-1/(z[-1]-z[j]),1/(z[-1]-z[j])]
    g=np.zeros(13);g[mi]=a/np.sqrt(1-k*m*m)
    return a@distance(m,k),sqrt(g@C@g),g
print('interior z, scaled mixed coefficient, marginal linear error')
for j in range(1,5):print('%.3f %.7f %.7f'%(z[j],*hat(j)[:2]))
print('k, scaled coefficient, propagated error')
for k in [-.0001,-.00001,0,.00001,.0001,.0005]:print('%+.7f %+.7f %.7f'%(k,*hat(3,k)[:2]))
# Endpoint-independent sign test for any nonincreasing radial distance.
# Average distances either side bracket h at the interior knot.
a,b,g=hat(3)
print('scaled allowed range under nonincreasing radial history, central inputs %.7f to zero'%(h[-1]-h[0]))
print('radial endpoints, differences with uncertainty')
for i in range(1,6):print('%.3f %.3f %.7f %.7f'%(z[0],z[i],h[i]-h[0],sqrt(s[i]**2+s[0]**2)))
# Exact rational brackets for the L-infinity fit with marginal errors.
# Bound each square root in an interval of width 1e-14 by exact integer arithmetic.
from math import isqrt
grid=10**14
sig=[]
for i in hi:
    y=F((base/'cov.txt').read_text().splitlines()[i].split()[i])
    q=isqrt((y*grid**2).numerator//(y*grid**2).denominator)
    sig.append(F(q,grid));assert sig[-1]**2<=y< (sig[-1]+F(1,grid))**2
X=[(1+t)**3 for t in keys]
Y=[F(data[i][1]) for i in hi]
def bounds(t,wider):
    r=[t*(y+F(int(wider),grid)) for y in sig]
    assert all(y>e for y,e in zip(Y,r))
    L=[1/(v+e)**2 for v,e in zip(Y,r)]
    U=[1/(v-e)**2 for v,e in zip(Y,r)]
    slopes=[((L[j]-U[i])/(X[j]-X[i]),i,j) for i in range(6) for j in range(i+1,6)]
    limits=[((U[j]-L[i])/(X[j]-X[i]),i,j) for i in range(6) for j in range(i+1,6)]
    low=max(slopes+[(F(0),-1,-1)])
    high=min(limits+[(U[j]/X[j],-1,j) for j in range(6)])
    return low,high,L,U
l=F(0);r=F(5)
for _ in range(40):
    t=(l+r)/2
    lo,up,_,_=bounds(t,False)
    if lo[0]<=up[0]:r=t
    else:l=t
l=F(int(l*10**7),10**7);r=l+F(1,10**7)
lo,up,_,_=bounds(l,True);assert lo[0]>up[0]
print('min radial box units between %.7f and %.7f'%(l,r))
print('incompatible slope pairs at lower endpoint',lo[1:],up[1:])
lo,up,L,U=bounds(r,False)
slope=(lo[0]+up[0])/2
intercept=max([F(0)]+[a-slope*x for a,x in zip(L,X)])
assert slope>0 and intercept>0 and all(a<=slope*x+intercept<=b for a,b,x in zip(L,U,X))
print('feasible slope %.12f intercept %.12f'%(slope,intercept))
# Predict the transverse contrast using a line picked only from the radial data.
from scipy.integrate import quad
A=float(slope);B=float(intercept)
d=lambda t:(A*(1+t)**3+B)**(-.5)
T=lambda a,b:quad(d,a,b,epsabs=1e-12)[0]/(b-a)
pred=T(z[3],z[5])-T(z[0],z[3])
print('radial fit implied transverse comparison %.7f, observed minus this %.7f'%(pred,a-pred))
print('linear correlation of transverse contrast with each radial value')
print(' '.join('%.5f'%x for x in ((g@C)[hi]/(b*s))))
# Correlated joint fit to six radial values and the one preselected contrast.
from scipy.optimize import least_squares
from scipy.stats import chi2
W=np.zeros((7,13));W[:6]=np.eye(13)[hi];W[6]=g
V=W@C@W.T
y=W@v
R=np.linalg.cholesky(V)
def fit(p):
    a0,b0=np.exp(p)
    f=lambda t:(a0*(1+t)**3+b0)**(-.5)
    def avg(j,k):
        return quad(f,z[j],z[k],epsabs=1e-12)[0]/(z[k]-z[j])
    return np.r_[f(z),avg(3,5)-avg(0,3)]
def residual(p):
    return np.linalg.solve(R,fit(p)-y)
def estimate(n):
    ans=least_squares(lambda p:residual(p)[:n],np.log([A,B]),xtol=1e-13,ftol=1e-13,gtol=1e-13)
    assert ans.success and np.linalg.norm(ans.grad,ord=np.inf)<1.e-4
    r=residual(ans.x)
    score=r[:n]@r[:n]
    print('n%d slope %.10f intercept %.10f chi2 %.5f dof %d asymptotic_tail %.5f implied contrast %.6f'%(
        n,*np.exp(ans.x),score,n-2,chi2.sf(score,n-2),fit(ans.x)[-1]))
    return score
base_score=estimate(6)
more=estimate(7)
print('added misfit after joint refit %.5f'%(more-base_score))
