"""An exact family of quadratures and numerical reconstruction of every tested history."""
from fractions import Fraction as F
from math import sqrt,pi
import numpy as np
from numpy.linalg import norm
from itertools import product

def adj(a):return a.conj().T
def close(a,b):
    if not np.allclose(a,b,atol=3e-12,rtol=0):raise AssertionError(norm(a-b))

def quadrature(a,k):
    return a**k*(1+a*a+k*(1-a*a))/(1-a*a)**3

def window(d):
    # Both infinite tails are geometric. The occupied input has amplitude r^|m|.
    r=F(1,3)
    a=float(r)
    c=sqrt(1-a*a)
    n=2*d+3
    L=2*n+1
    residual=(1-r)**(-4)-quadrature(r,0)-2*sum(quadrature(r,j) for j in range(1,n+1))
    assert 0<residual<(1+r)**(-4)
    A=np.zeros((n,n))
    A[0,0]=A[-1,-1]=a
    for j in range(n-1):
        A[j+1,j]=c if j==0 or j==n-2 else 1
    gap=np.zeros(n);gap[0]=c;gap[1]=-a
    close(np.eye(n)-A@A.T,np.outer(gap,gap))
    state=np.array([a**(d+1)/c]+[a**abs(j) for j in range(-d,d+1)]+[a**(d+1)/c])
    state/=norm(state)
    mark=np.diag(np.array([0]*(d+1)+[1]*(d+2)))
    z=np.exp((2j*pi/L)*np.arange(L))
    weights=np.full(L,float(quadrature(r,0)))
    for j in range(1,n+1):
        weights+=2*float(quadrature(r,j))*(z**j).real
    assert min(weights)>0
    J=np.array([np.conj(np.linalg.solve(np.eye(n)-w.conjugate()*A,gap))*
                abs(1-a*w)**2*sqrt(t/L) for w,t in zip(z,weights)])
    U=np.diag(z)
    P=J@mark@adj(J)
    close(adj(J)@J,np.eye(n))
    close(adj(J)@U@J,A)
    close(P@P,P)
    close(np.linalg.matrix_power(U,L),np.eye(L))
    # Test all histories, both directions. Every intermediate vector is retained.
    eq=[(A,U),(A.T,adj(U)),(mark,P),(np.eye(n)-mark,np.eye(L)-P)]
    xs=state[:,None];ys=J@xs
    total=1
    for depth in range(d):
        xs=np.column_stack([x@xs for x,y in eq])
        ys=np.column_stack([y@ys for x,y in eq])
        close(J@xs,ys)
        total+=xs.shape[1]
    # Beyond the window the two answers differ. Return at time L to original input.
    clean=float(state@mark@state)
    later=norm(P@np.linalg.matrix_power(U,L)@J@state)**2
    close(clean,later)
    close(clean,.9)
    still_after=1-F(1,10)*r**(2*L)
    assert still_after>F(999,1000)
    print(f"Depth {d}, span {n}, exact period {L}, {total} histories. Returned weight {later:.6f} versus 1 - 1/(10*9^{L}).")

for steps in range(1,7):window(steps)
