"""Quadrature on U(2) class functions, mode and clock checks."""
import numpy as np
from math import pi
t=(np.arange(128)+.5)*2*pi/128
x=((np.arange(96)+.5)*pi/96)[:,None]
weights=np.broadcast_to(2*np.sin(x)**2/(t.size*x.size),(x.size,t.size))
def mode(n,l):
    return np.sqrt(2)*np.sin(2*n*t)*np.sin((l+1)*x)/np.sin(x)
inds=[(n,l) for n in range(1,7) for l in range(0,14,2)]
psi=np.stack([mode(n,l) for n,l in inds])
A=inds.index((2,0)); B=inds.index((1,2))
flat=psi.reshape(len(psi),-1)
def overlap(obs):
    return (flat*(weights*obs).ravel())@flat.T
oa,ob=np.cos(2*t),4*np.cos(x)**2-1
one=np.eye(len(inds))
assert np.max(abs(overlap(1)-one))<5e-14
D=overlap(oa); H=overlap(ob)
assert np.max(abs(D[:,0]-.5*one[A]))<5e-14
assert np.max(abs(H[:,0]-one[B]))<5e-14
print('Haar basis',len(inds),'modes. Ground projections 0.5 A, 1 B.')
for L in (1,3,2):
    J=0.375; m0=1.2
    E=np.array([m0+J*(L*4*n*n+l*(l+2)) for n,l in inds])
    a,b=E[A]-E[0],E[B]-E[0]
    assert E[0]==E.min() and np.allclose([a,b],[12*L*J,8*J])
    def lower(i):
        return np.where((np.abs(D[i,:])+np.abs(H[i,:])>1e-10)&(E<E[i]-1e-10))[0].tolist()
    assert lower(A)==[0] and lower(B)==[0]
    for j,O in [(A,D),(B,H)]:
        for tau in np.linspace(0,16,200):
            state=(one[0]+one[j])*np.exp(-1j*E*tau)/np.sqrt(2)
            val=np.vdot(state,O@state)
            expected=(0.5*np.cos(a*tau) if j==A else 0.5+np.cos(b*tau))
            assert abs(val-expected)<2e-13
    print('lambda %g, gaps %.6f %.6f, ratio %.6f, m %.6f'%(L,a,b,a/b,E[0]))
print('lambda=2 is the countermodel with independent inertia.')
print('1200 proper-time readouts. PASS')
