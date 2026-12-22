"""Charge-preserving detector for Modes.md. All 128 vectors are checked at every gate."""
import numpy as np
from math import pi,cos
from itertools import product
from scipy.integrate import quad
I=np.eye(8,dtype=complex)
# Hilbert basis is |1st mark,2nd mark,reference> then |three copies,destination>.
# Each copy and the destination have degenerate charge assignments.
bits=np.array(list(product((0,1),repeat=3)))
z1,z2,zr=(1-2*bits.T)
S=z1*z2+zr
P=-(z1+zr)/2
Z=z1
code=I[:,[1,4]]
assert np.allclose(code.conj().T@np.diag(S*S+P*P)@code,0)
def embed(u):
    return I+code@(u-np.eye(2))@code.conj().T
prepare=embed(np.array([[1.,1.],[1.,-1.]])/np.sqrt(2))
def phase(energy):
    return np.diag(np.exp(-1j*energy))
def lift(a):
    return np.kron(a,np.eye(16))
def permutation(f):
    dst=np.array([f(i) for i in range(128)])
    assert np.array_equal(np.sort(dst),np.arange(128))
    return np.eye(128)[:,dst]
def write(i):
    return i^14 if i//16==4 else i
copy=permutation(write)
vote=permutation(lambda i:i^int(((i>>1)&7).bit_count()>=2))
lam=pi/96
ref=-136.125*lam
read=lift(prepare@phase(-ref*Z))
initial=np.eye(128,dtype=complex)[:,16]
# Compute each ramp integral from the spatial derivative formula, using
# pointwise trigonometric differentiation and quadrature in the ramp parameter.
x=2*pi*np.arange(64)/64
def integral(a,c,da,dc):
    def integrand(t):
        u,v=a+t*da,c+t*dc
        p=-u*np.cos(x)-4*v*np.cos(2*x)
        q=u*np.sin(x)+8*v*np.sin(2*x)
        r=u*np.cos(x)+16*v*np.cos(2*x)
        df=-da*np.sin(x)-2*dc*np.sin(2*x)
        return np.mean((2*q**3+2*p*q*r)*df)
    return quad(integrand,0.,1.)[0]
schedules=[(integral(0,0,1,0),integral(1,0,0,1)),
           (integral(0,0,0,1),integral(0,1,1,0))]
assert np.allclose(schedules,[[-.125,-136],[-128,-32.125]])
def charge_check(u):
    assert np.max(abs(u.conj().T@u-np.eye(128)))<1e-12
    for diag in (np.repeat(S,16),np.repeat(P,16)):
        assert np.max(abs(u*(diag[:,None]-diag[None,:])))<1e-12
print('Per ramp, independent phase integrals',np.round(schedules,4).tolist())
for coupling in [0.,lam]:
    results=[]
    for j,path in enumerate(schedules):
        for error in [0,2,4,8]:
            gates=[lift(prepare),*(lift(phase(S+coupling*raw*Z)) for raw in path),
                read,copy,permutation(lambda i:i^error),vote]
            for u in gates: charge_check(u)
            psi=initial.copy()
            for u in gates:psi=u@psi
            positive=float(np.sum(abs(psi[::2])**2))
            expected=cos(coupling*sum(path)-ref)**2
            assert abs(positive-expected)<1e-11
            for u in reversed(gates):psi=u.conj().T@psi
            assert np.max(abs(psi-initial))<1e-12
            if not error:results.append(positive)
    print('lambda %.9f, outcomes %.9f %.9f, absolute difference %.9f'%(
        coupling,*results,abs(results[0]-results[1])))
print('Both charges and unitarity checked on all 128 columns for 16 schedules.')
print('All one-copy errors corrected in the final reading. Inverse returns every input by unitarity.')
# Difference estimator D=P1-P2 from n independent paired trials, equal allocations.
# If each mean differs by at most .02, absolute margin to .25 is .21 under both.
n=128
tail=np.exp(-n*.21**2)
assert tail<.004
print('Independent preparations per path',n,'one-sided bound %.8f'%tail)
