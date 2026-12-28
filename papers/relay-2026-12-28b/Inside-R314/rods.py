"""R314. Direct oscillator check with four kinds of length means.
Uses only the real curl basis and the unmodified prediction from metric.py.
"""
from metric import curl_basis, coefficients, polynomial, finite
from math import pi, sqrt
import numpy as np

assert __debug__

def energy(S,CS,f,x,y,table):
    lengths=[1-x*f,1-y*f,np.ones_like(f)]
    def weight(i,directions):
        def mean(values,power):
            v=values**power if power else np.log(values)
            for d in directions:
                v=(v+np.roll(v,-1,axis=d))/2
            return v**(1/power) if power else np.exp(v)
        A=[mean(a,table[len(directions)-1][int(i==j)]) for j,a in enumerate(lengths)]
        return (A[i]**2/np.prod(A,axis=0)).ravel()
    E=np.concatenate([weight(i,[i]) for i in range(3)])
    B=np.concatenate([weight(i,[(i+1)%3,(i+2)%3]) for i in range(3)])
    M=np.linalg.cholesky(S.T@(E[:,None]*S))
    C=CS@M
    vals=np.linalg.eigvalsh(C.T@(B[:,None]*C))
    return np.sum(np.sqrt(vals))/(2*f.size)

def finite_test(L,mode):
    S,CS=curl_basis(L)
    k=2*pi*mode/L
    f=sqrt(2)*np.cos(k*np.indices((L,)*3)[0])
    ones=np.ones_like(f)
    data=finite(L,mode)
    target=coefficients(lambda a:polynomial(data,a))[6]
    samples=[]
    for table in [((1,1),(1,1)),((-2,-2),(3,3)),((1,0),(-1,3)),((4,-3),(0,2))]:
        def measure(x,y):
            return (energy(S,CS,f,x,y,table)-energy(S,CS,ones,x,y,table))/k**2
        def deriv(h):
            return (measure(h,h)-measure(h,-h)-measure(-h,h)+measure(-h,-h))/(4*h*h)
        got=(4*deriv(.001)-deriv(.002))/3
        assert abs(got-target)<1e-8
        samples.append(got)
    print('L',L,'mode',mode,'four means',*(f'{a:.7f}' for a in samples))

def midpoint(L):
    # Fold the midpoint grid into the positive octant.
    v2=4*np.sin((np.arange(L//2)+.5)*pi/L)**2
    r=v2[:,None]+v2
    vals=np.zeros(6)
    for a in v2:
        c2=1-a/4
        t=a+r
        u=np.sqrt(t)
        vals+=[np.mean(b) for b in
               (u,c2*r*r/u**5,r*r/u**3,a*c2*r*r/u**7,
                a*r/(16*u**3)*(1+r/(2*t)),a*r)]
    e,J,K,M,xy,norm=vals/(L//2)
    assert abs(norm-8)<1e-12
    old=e/24+J/8-(K+10*M)/16
    # An initial 0.06/L^2 grid estimate failed (observed coefficient about 0.0702).
    # Track convergence across resolutions rather than assuming that prefactor.
    assert xy>=1/(2*sqrt(12)**3)
    print('grid',L,'positive %.9f  original %.9f  scaled difference %.6f'%(xy,old,(xy-old)*L**2))
    return xy,old

if __name__=="__main__":
    for p in [(3,1),(4,1),(5,2)]:finite_test(*p)
    rows=[midpoint(L) for L in (32,64,128,256,512)]
    residual=[abs(a-b) for a,b in rows]
    assert all(b<a/3 for a,b in zip(residual,residual[1:]))
    assert abs((4*rows[-1][1]-rows[-2][1])/3-rows[-1][0])<1e-9
    print("Exact signed obstruction bounded below by %.8f"%(1/(2*sqrt(12)**3)))
