"""Gaussian integral operator and the finite, centered binomial kernels."""
import os
for key in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']:os.environ[key]='1'
from math import pi,sqrt,exp,comb
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import eigvalsh,svdvals,toeplitz
from numpy.polynomial.legendre import leggauss
nodes={k:leggauss(k) for k in (72,144)}
def limit(a,b,N=72):
    u,v=nodes[N]
    d=(u[:,None]*a-u[None,:]*b)/2
    K=sqrt(a*b/(2*pi))*np.sqrt(v[:,None]*v[None,:])*np.exp(-2*d*d)
    return float(svdvals(K)[0])**2
def p(t,N=72):return limit(2*t,2*t,N)
def finite(n,r,s):
    a=np.arange(-r,r+1)
    b=np.arange(-s,s+1)
    z=np.zeros(r+s+1)
    z[0]=comb(n,n//2)/2**n
    for j in range(min(len(z)-1,n//2)):
        z[j+1]=z[j]*(n//2-j)/(n//2+j+1)
    f=z[abs(b[:,None]-a[None,:])]
    return float(svdvals(f)[0])**2
def drift(n,beta,r):
    # Multiply the actual centered stencil, then take its best singular value.
    v=np.array([1+0j])
    for j in range(n):
        d=1 if j%2==0 else -1
        u=np.exp(1j*d*(j-(n-1)/2)*beta)
        v=(np.r_[v,0]+u*np.r_[0,v])/2 if d==1 else (np.r_[0,v]+u*np.r_[v,0])/2
    return float(svdvals(toeplitz(v[n//2:n//2+2*r+1],v[n//2:n//2-2*r-1:-1]))[0])**2
if __name__=="__main__":
    print("Target, delay coefficient and width coefficient. Two quadrature resolutions agree.")
    for goal in [.25,.5,.75,.9,.95,.99]:
        answers=[brentq(lambda t:p(t,m)-goal,.01,10) for m in nodes]
        assert abs(answers[0]-answers[1])<2e-9
        print("%.2f %.8f %.8f"%(goal,answers[1],2*answers[1]))
    print("Delay coefficient, limiting probability, half/three-halves split, finite n=256,1024,4096")
    for t in [.25,.5,1,1.5,2,3,4]:
        opt=p(t)
        off=limit(t,3*t)
        assert off<opt
        assert all(limit(t*2*(1-u),t*2*(1+u))<=opt+1e-10 for u in np.arange(1,20)/20)
        vals=[finite(n,round(t*sqrt(n)),round(t*sqrt(n))) for n in [256,1024,4096]]
        print("%.2f %.7f %.7f %.7f %.7f %.7f"%(t,opt,off,*vals))
    print("Scaled linear drift, limiting probability at coefficient 1 and three discrete kernels")
    for c in [0,1,3,5,10]:
        theory=exp(-c*c/48)*p(1)
        vals=[drift(n,c*n**(-1.5),int(sqrt(n))) for n in [64,256,1024]]
        assert abs(theory-vals[-1])<.02
        print("%2d %.7f %.7f %.7f %.7f"%(c,theory,*vals))
