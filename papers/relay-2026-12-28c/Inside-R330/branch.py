"""Moving spectral branch. Exact fractions for the small symbolic identities.
Root tracking below illustrates the argument numerically and does not prove it."""
from fractions import Fraction as F
from math import pi
import numpy as np

def beta(n,y):
    # Trailing Schur complement on the end with interior diagonal 3.
    d=1+y*y
    for j in range(n-2):
        d=3-1/d
    return 1-1/d

def M(n,z,y):
    D=np.diff(np.eye(n),axis=0)
    return D.T@D+np.diag([z*z]+[1]*(n-2)+[y*y])
def base(n,z,y):
    return -np.sqrt(np.linalg.eigvalsh(M(n,z,y))).sum()
def loop(n,y,steps):
    z0=1j*np.sqrt(float(beta(n,y)))
    r=1e-3
    # Track simple eigenvalues around only the ramification, away from real controls.
    previous=None
    for t in np.linspace(0,2*pi,steps+1):
        z=z0+r*np.exp(1j*t)
        q=np.linalg.eigvals(M(n,z,y))
        if previous is None:
            vals=q[np.argsort(abs(q))]
            prevroot=np.sqrt(vals)
            start=prevroot.copy()
        else:
            inds=np.argmin(abs(previous[:,None]-q[None,:]),axis=1)
            assert len(set(inds))==n
            vals=q[inds]
            roots=np.sqrt(vals)
            choose=abs(roots-prevroot)<abs(roots+prevroot)
            prevroot=np.where(choose,roots,-roots)
        previous=vals
    assert np.allclose(prevroot[0],-start[0],atol=1e-8)
    assert np.allclose(prevroot[1:],start[1:],atol=1e-8)
if __name__=='__main__':
    print('n, beta(1), beta(2), width of the change (decimal)')
    for n in range(2,14):
        b=[beta(n,F(i,4)) for i in range(1,17)]
        assert all(0<p<q<1 for p,q in zip(b,b[1:]))
        if n<=7: print(n,b[3],b[7],f'{float(b[7]-b[3]):.9f}')
        for y in (1.,1.5,2.):
            z0=1j*np.sqrt(float(beta(n,y)))
            e=np.linalg.eigvalsh(M(n,z0,y))
            assert abs(e[0])<1e-10 and e[1]>.01
            loop(n,y,96)
    print('36 loops. One root changed sign per loop.')
    # A binary right control can be fooled by an independent complementary chain.
    # Extend the switch to r in [0,1] by a controlled linear interpolation of hopping.
    for n in (2,3,4):
        # E_target(z,y)+E_comp(z,3-y) agrees at y=1,2 for every positive z.
        def energy(z,y):return base(n,z,y)+base(n,z,3-y)
        assert all(abs(energy(z,1.)-energy(z,2.))<1e-12 for z in np.linspace(.2,3,17))
        miss=energy(2.,1.5)-energy(1.,1.5)-energy(2.,1.)+energy(1.,1.)
        assert abs(miss)>1e-8
        print('Extra setting residual n=%d: %.10f'%(n,miss))
