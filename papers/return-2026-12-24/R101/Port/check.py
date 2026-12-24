"""Geometric ports and the effective expansion curve. Synthetic, dimensionless."""
from fractions import Fraction as F
from math import sqrt
import numpy as np
from scipy.integrate import quad
def param(q):
    return ((1+q)/(1-q))**2,4*q/(1+q)**2
def x_at(z,c):
    h=sqrt(abs(c/(1-c)))
    return z+(h*np.arctan(h*np.tanh(z)) if c>=0 else -h*np.arctanh(h*np.tanh(z)))
def test():
    for q in [F(-1,3),F(0),F(1,3)]:
        b,c=param(q)
        cap=(1-q*q)/4
        P=[cap*q**j for j in range(32)]
        assert all(P[i]*P[j]==P[i+j]*P[0] for i in range(16) for j in range(16))
        y=F(1,2)
        print('q',q,'overlap',q*q,'B',b,'c',c,'H^2/low density extrapolation at half', (1-y)*(1-c*y)**2)
    count=0
    for q in np.arange(-8,9)/10:
        b,c=param(q)
        theta=np.linspace(.012,np.pi-.01,321)
        a=np.sin(theta/2)**2
        den=1+(b-1)*a
        y=b*a/den
        j=np.arange(1,257)
        w=(1-q*q)/4*q**(j-1)
        exact=2*(1-np.cos(np.outer(theta,j)))@w
        d=2*np.sin(np.outer(theta,j))@(j*w)
        assert max(abs(exact-y))<1e-13
        assert max(abs(d*d-b*y*(1-y)*(1-c*y)**2))<1e-11
        cross=w[np.add.outer(range(48),range(48))]
        S=np.linalg.svd(cross,compute_uv=False)
        assert S[1]<1e-13
        # Two ports on distinct half-lines embedded in one ladder.
        left=np.r_[q**np.arange(220),0.]
        next_port=np.r_[0.,q**np.arange(220)]
        assert abs((left@next_port/(left@left))**2-q*q)<1e-13
        assert (not np.any(cross[:,1:]))==(q==0)
        for z in np.linspace(-4,4,33):
            assert abs(x_at(z,c)-quad(lambda v:1/(1-c/np.cosh(v)**2),0,z,epsrel=1e-13,epsabs=1e-13)[0])<2e-10
        count+=len(theta)
    print('Fourier symbols, expansion identity:',count,'angles. 17 port ranks and 561 clock integrals checked.')
    # A finite Toeplitz range can never have one port unless the range is one.
    for R in range(1,11):
        A=np.array([1./(1+i) if i<R else 0 for i in range(2*R)])
        assert np.linalg.matrix_rank(A[np.add.outer(range(R),range(R))])==R
    print('Range 1..10 sharp rank tests passed.')
    # Hidden long jumps: finite data do not prove a bound on the far tail.
    for R in (8,32,128,512):
        eps=1/R
        # Symbol 2(1-cos theta) + 2 eps (1-cos R theta)
        print('Range %3d, uniform symbol perturbation <= %.7f, low-momentum curvature ratio %d'%(R,4*eps,1+R))
if __name__=='__main__':test()
