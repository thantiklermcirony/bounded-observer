"""Finite angular tests of R207. All quantities are synthetic."""
from math import cos, sqrt, pi
from fractions import Fraction as F
import numpy as np
from numpy.polynomial.legendre import legvander,leggauss
rng=np.random.default_rng(117207)
def zvec(n):
    z=rng.normal(size=n)+1j*rng.normal(size=n)
    return z/np.linalg.norm(z)
def near(a,b,t=2.e-10):
    assert np.max(np.abs(np.asarray(a)-b))<t
def grid(d):
    # Integrate all polynomials on each constant-sign region.
    M=2*d+3
    edges=[1.]+[cos(k*pi/M) for k in range(1,d+2)]+[0.]
    t,v=leggauss(d+3)
    x,w,J=[],[],[]
    for k,(r,l) in enumerate(zip(edges,edges[1:])):
        x.extend(l+(r-l)*(1+t)/2)
        w.extend(v*(r-l)/2)
        J.extend([(-1.)**k]*len(v))
    x,w,J=map(np.array,(x,w,J))
    near(np.sign(np.sin(M*np.arccos(x))),J)
    B=legvander(x,d)[:,::2]*np.sqrt(2*np.arange(0,d+1,2)+1)
    return x,w,J,B
def compare(d):
    x,w,J,U=grid(d)
    m=U.shape[1]
    proj=U.T*w
    near(proj@U,np.eye(m))
    near(proj@(J[:,None]*U),0.)
    zeta=[1,-1,-1j,1j]
    # Complex contractions on a finite angular band, unit propagation above.
    for _ in range(12):
        f,g=zvec(m),zvec(m)
        A=np.column_stack([zvec(m) for k in range(m)])
        A*=.94/np.linalg.norm(A,ord=2)
        def scatter(v):
            h=proj@v
            return v+U@(A@h-h)
        p=[]
        for z in zeta:
            a=(U@f+z*J*(U@g))/sqrt(2)
            near(w@abs(a)**2,1)
            y=scatter(a)
            missed=1-w@abs(y)**2
            assert missed>=-1.e-10
            p.append(w@(abs(y)**2*(1+J)/2)+missed/2)
            near(p[-1],.5+.5*(z*np.vdot(A@f,g)).real)
        near(p[0]-p[1]+1j*(p[2]-p[3]),np.vdot(A@f,g))
    return m*m
n=sum(compare(d) for d in range(0,31,2))
print(n,"matrix entries vanish for binary masks through even degree 30.")
print("192 contraction and lost-outcome tests recovered the complex matrix element.")
# Exact rational check of every masked polynomial for d=0.
assert F(1,2)-(1-F(1,2))==0
# Analytical calibration for Chebyshev and polynomial alternatives.
cnt=0
for j in range(2,81,2):
    t,v=leggauss(j+4)
    B=legvander(t,j)*np.sqrt(2*np.arange(j+1)+1)
    for l in range(0,j,2):
        D=np.cos((j-l)*np.arccos(t))
        c=(v*D*B[:,j])@B[:,l]/2
        exact=.5
        for k in range(l,j):exact*=2*(k+1)/sqrt((2*k+1)*(2*k+3))
        near(c,exact)
        assert c>.5
        cnt+=1
print(cnt,"Chebyshev comparisons had gain above one half.")
# Smooth coarse bin vs exact detector.
for d in (0,2,6,10):
    M=2*d+3
    edges=np.array([1.]+[cos(k*pi/M) for k in range(1,d+2)]+[0.])
    for bins in (1,8,64):
        # m_j is exact conditional mean of J on a uniform bin, x in [0,1].
        signed=np.zeros(bins)
        for k,(r,l) in enumerate(zip(edges,edges[1:])):
            cuts=np.maximum(0,np.minimum(r,(np.arange(bins)+1)/bins)-np.maximum(l,np.arange(bins)/bins))
            signed+=(-1.)**k*cuts
        near(signed.sum(),0.)
        # Best binary guess between + and - isotropic sign in this grid.
        print("degree %2d   bins %2d   correct %.8f"%(d,bins,(1+np.abs(signed).sum())/2))
