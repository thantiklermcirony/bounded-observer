"""Test the two moment identities for both independent launch directions."""
import numpy as np
from math import sqrt
from walk import bound

def record(L):
    # Complex linear walk with real coefficients.
    # Store real matrix elements for two independent polarization launches.
    T=400*L
    u=np.zeros((2*T+3,2))
    v=np.zeros_like(u)
    zer=T+1
    u[zer,0]=1.
    v[zer,1]=1.
    Y=np.zeros((T//2,2))
    a,b=.4,sqrt(21)/5
    for t in range(1,T+1):
        m=zer-t+1
        n=zer+min(t-1,L+t//2-1)+1
        x,y=u[m:n],v[m:n]
        w,z=a*x+b*y,-b*x+a*y
        u[m+1:n+1]=w
        u[m-1:m+1]=0.
        v[m-1:n-1]=z
        v[n-1:n+1]=0.
        if t%2==0:
            pos=zer+L+t//2
            Y[t//2-1]=u[pos]
            u[pos]=0.
    assert np.max(abs(Y.T@Y+u.T@u+v.T@v-np.eye(2)))<1e-11
    return Y

def test(L):
    Y=record(L)
    # Changing the sign of the left output at each step multiplies
    # each path by (-1)^number_of_left_steps. A given arrival has a fixed count.
    k=np.arange(1,len(Y)+1)
    assert not Y[(k-L)%2!=0].any()
    signs=np.where(((k-L)//2)%2==0,1.,-1.)
    Z=Y*4.**L*signs[:,None]
    if L==1:assert abs((Y*4).sum(axis=0)[0]-1)>.4
    W=np.array([1.,8/sqrt(21)])
    Wp=np.array([0.,4/(5*sqrt(21))])
    c=L/4-.09*np.arange(1,len(Y)+1)
    e0=np.max(abs(Z.sum(axis=0)-W))
    e1=np.max(abs(c@Z-Wp))
    # Theory bounds truncation. Numerical tolerance covers rounding too.
    assert max(e0,e1)<2e-10+1000*L*(2*(729/800)**200)**L
    lo,hi=np.linalg.eigvalsh(Z.T@Z)
    assert lo>=1/(50000000*L**3)
    assert hi<=4
    assert abs(np.linalg.norm(Y[L-1])/.4**(2*L-1)-1)<1e-11
    print('%3d  %.8e  %.8e  %.9f  %.9f'%(L,lo/16.**L,hi/16.**L,lo,hi))

if __name__=='__main__':
    rho=729/800
    assert 2*rho**200<1e-7
    print('T=400 L.   minimum       maximum       minimum x16^L   maximum x16^L')
    for L in (1,2,3,4,6,8,12,16,24,32):test(L)
    print('Both signed arrival moments, full two-input conservation and exponent bounds passed.')