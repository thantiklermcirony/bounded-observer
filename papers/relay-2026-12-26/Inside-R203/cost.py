"""Local free probes in three space dimensions. No observation data."""
from math import pi, sqrt, exp, log, asinh, ceil, cos
import numpy as np

vol = 4*pi/3
phase = (2*pi)**3
c0, c1, c2 = 52*pi/15, 28*pi/3, 5*pi

def norm_cost(y):
    return sqrt(c0*(c1+c0*y*y)) + y*y*(c0+c2*c2/(4*pi*pi))

def estimates(R,m,P,E):
    y = R*sqrt(P**2+m**2)
    assert P*R<pi/2
    e = min(E,2*pi/(3*R))
    low = e*vol*R**3*exp(-3*e*R/(2*pi))*cos(P*R)**2
    high = min(E*vol*R**3*(1+4*y*y/9), R**2*norm_cost(y))
    assert 0<low<=high
    band = 2*pi*(P*sqrt(P**2+m**2)-m*m*asinh(P/m)) if m else 2*pi*P**2
    return low*band/phase, high*band/phase, band/phase

# Ball form factor. Expansion avoids cancellation in the origin bin.
def ball(u):
    v = np.maximum(u,.02)
    f = 3*(np.sin(v)-v*np.cos(v))/v**3
    x = u*u
    return np.where(u<.02, 1-x/10+x*x/280-x*x*x/15120, f)

# Compute the coherent exponent via radial quadrature. The tail comparison
# controls truncation of the integral, not the quadrature error below cutoff.
t,w = np.polynomial.legendre.leggauss(40)
nodes = (np.arange(1024)[:,None]+(t+1)/2).reshape(-1)
weights = np.tile(w/2,1024)
def radial(mR):
    return float((2/(3*pi))*np.dot(weights,nodes**2*ball(nodes)**2 /
                                    np.sqrt(nodes**2+mR*mR)))
tail = 6/pi*(.5/1024**2 + 2/(3*1024**3) + 1/(4*1024**4))
assert 0<3/(2*pi)-radial(0)<tail
# Spatial overlap identity and extension constants.
u = t+1
assert abs(np.dot(w,pi*(4+u)*(2-u)**2/12)-pi)<1e-12
v = (t+3)/2
assert abs(vol+2*pi*np.dot(w,v**2*(2-v)**2)-c0)<1e-12
assert abs(2*pi*np.dot(w,v**2)-c1)<1e-12
assert abs(vol+2*pi*np.dot(w,v**2*(2-v))-c2)<1e-12

print("m = P = E = 1. One-particle bin, single probe.")
print("radius     lower         quadrature    upper          trials for 3 probes")
for R in (.5,.25,.125,.0625,.03125,.015625):
    lo,hi,b = estimates(R,1,1,1)
    s = R*radial(R)
    p = (t+1)/2
    integral = 2*pi*np.dot(w,p*p*ball(R*p)**2/np.sqrt(1+p*p))
    actual = exp(-s)*vol*R**3*integral/phase
    assert lo<actual<hi
    runs = ceil(log(3/.05)/lo)
    print(f"{R:.6f}   {lo:.6e}  {actual:.6e}  {hi:.6e}  {runs}")
    assert 3*exp(-runs*lo)<=.05

# Unit real tight frames, including redundant frames. An extra species
# direction can be absent, and the sources can all be parallel.
def frame(n,q):
    a=np.arange(n)*2*pi/n
    if n==q:
        return np.eye(n)
    rows=[np.ones(n)] if q%2 else []
    for k in range(1,q//2+1):
        rows.extend([sqrt(2)*np.sin(k*a),sqrt(2)*np.cos(k*a)])
    return np.array(rows)/sqrt(q)
count=0
for n in range(1,17):
    for q in range(1,n+1):
        U=frame(n,q)
        assert np.allclose(np.sum(U**2,axis=0),1)
        assert np.allclose(U@U.T,n/q*np.eye(q))
        if q>1:
            assert np.linalg.matrix_rank(np.repeat(U[:,:1],n,axis=1))==1
        for m,P,E,R in ((1,1,1,.2),(2,.1,3,.04),(.2,5,1,.02),(1,1,1e4,.1)):
            lo,hi,b=estimates(R,m,P,E)
            e=min(E,2*pi/(3*R))
            s=e*R*radial(m*R)
            for p in (.05*P,.2*P,.6*P,P):
                scale=exp(-s)*vol*R**3*e*float(ball(np.array(R*p)))**2
                X=sqrt(scale)*U
                v=np.linalg.svd(X,compute_uv=False)[-1]**2*q/n
                assert lo/b<=v<=hi/b
                count+=1
print(count,"weighted rank checks. Repeated sources had rank one.")
for E,exponent in ((1,3),(1e10,2)):
    R=1.e-5
    L,H,_=estimates(R,1,1,E)
    l,h,_=estimates(R/2,1,1,E)
    assert abs(L/l - 2**exponent)<.0001
    assert abs(H/h - 2**exponent)<.0001
    print("Power",exponent,"bounds under halving",f"{L/l:.6f}",f"{H/h:.6f}")
print("Exact bounds are analytical. Numerical examples use synthetic free fields.")
