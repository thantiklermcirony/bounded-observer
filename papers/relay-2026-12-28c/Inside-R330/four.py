"""Finite chain contrast. NumPy only, dimensionless energies with m=J=u=v=1."""
from math import pi, acosh, exp, sinh, sqrt
import numpy as np
a0=acosh(1.5)
s0=sinh(a0)
q0=4*s0**2/(2-exp(-a0))**2
const=q0*sqrt(s0)/(2*sqrt(pi))
def low(n):
    return .8/pi*exp(-2*n*a0-1/s0)/sqrt(n)
def asym(n):
    return const*exp(-2*n*a0)/sqrt(n)
def scaled(n,N):
    # Integrate in variable z=sqrt(n)*w, using the positive expression.
    nodes,weights=np.polynomial.legendre.leggauss(N)
    theta=(nodes+1)*pi/4
    z=np.tan(theta)
    x=1+z*z/n
    a=np.arccosh(1+x/2)
    prod=1-np.exp(-2*n*a)
    diag=(1-np.exp(-a)*(1-np.exp(-2*(n-1)*a))/prod)/x
    weighted=4*np.sinh(a)**2*np.exp(-2*n*(a-a0))/(x*prod*(1+diag))**2
    q=weighted*exp(-2*n*a0)
    assert np.all(q>=0) and max(q)<1
    ratio=np.ones_like(q)
    np.divide(-np.log1p(-q),q,out=ratio,where=q>0)
    return np.dot(weights,weighted*ratio*(1+z*z))/4
def matrix(n,a,b):
    onsite=np.ones(n)
    onsite[0]+=a
    onsite[-1]+=b
    L=np.vstack([np.diag(np.sqrt(onsite)),np.diff(np.eye(n),axis=0)])
    E,V=np.linalg.eigh(L.T@L)
    assert min(E)>1-1e-12
    S=L@(V/np.sqrt(E))@V.T
    W=np.vstack([np.eye(n),-S])/sqrt(2)
    assert np.allclose(W.T@W,np.eye(n))
    return -np.sum(np.sqrt(E)),W
def direct(n):
    pairs=[matrix(n,a,b) for a,b in [(0,0),(1,1),(0,1),(1,0)]]
    gap=sum(pairs[i][0]*(1 if i<2 else -1) for i in range(4))
    s=abs(np.linalg.det(pairs[0][1].T@pairs[2][1])*np.linalg.det(pairs[1][1].T@pairs[3][1]))
    return gap,s
if __name__=='__main__':
    print("Chain, contrast, analytic floor, overlap, ratio to asymptotic, read time for g=floor/20")
    for n in (2,3,4,5,6,8,10,12,16,20,32,50,100):
        c1,c2=scaled(n,100),scaled(n,192)
        assert abs(c1-c2)<2e-11
        D=c2*exp(-2*n*a0)/sqrt(n)
        assert low(n)<D<.5
        g=low(n)/20
        assert g<=.01 and 4*g*g/(D*D)<.01 and (.95-pi*g)**2>.8281
        diff,s=direct(n)
        assert s>=.95
        if n<=8:assert abs(diff-D)<1e-12
        print("%3d %.8e %.8e %.7f %.7f %.6e"%(n,D,low(n),s,D/asym(n),pi/(2*g)))
    print("Scaled asymptotic coefficient %.10f."%const)
    print("Both quadratures and the overlap and transfer bounds passed.")
