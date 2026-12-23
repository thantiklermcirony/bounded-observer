"""Spectral contact with a bounded store. Constants and a finite matrix test."""
from flint import arb as A, ctx
import numpy as np
ctx.prec=192
P=2**34
h=A(1)/8
Q=8192
k=h*P
pi=A.pi()
s=(2*k*3*pi/A(5).sqrt()+9*pi*pi+A('0.07')*h*h*Q**2)/(2*P**2*h*h)
eps=(9*pi*pi+A('0.07')*h*h*Q**2)/(2*P*h*h)
d=4*8*pi*s
eta=A('1.24e-8')
loss=(2*eps+2*d+eta)**2+d*d
assert loss<A('7.53e-8')
assert (1+9*pi*pi/(5*h*h*P**2)+Q**2/A(P)**2)/2+A(1)/4<A('0.751')
print("Relative spectral norm bound",s.str(12))
print("Each contact norm budget",d.str(12),"combined loss",loss.str(12))
p=A('7.53e-8')
floor=(1-p).sqrt()-1/A(3).sqrt()
assert floor>A('0.4226')
print("Minimum discrepancy from common action on one input",floor.str(12))
# A small surrogate, one probe and one integer energy store.
# Compare direct energy-preserving compression with its sector-unitary completion.
rng=np.random.default_rng(68501)
D=4
levels=np.array([0,1,3,5])
U=np.linalg.qr(rng.normal(size=(D,D))+1j*rng.normal(size=(D,D)))[0]
probe=np.array([1,1j,1,-1j])/2
P0=np.diag([1.,0.,0.,0.])
def root(m):
    l,v=np.linalg.eigh((m+m.conj().T)/2)
    assert min(l)>-1e-12
    return (v*np.sqrt(np.maximum(l,0)))@v.conj().T
def realnorm(v): return np.vdot(v,v).real
def sweep(width,delay):
    store=np.arange(width)
    env=np.sin(np.pi*(store+1)/(width+1))
    env=env/np.linalg.norm(env)
    wave=env*np.exp(1j*delay*store)
    target=np.exp(1j*levels*delay)*(U@(np.exp(-1j*levels*delay)*probe))
    # Vector in each total-energy eigenspace, with a degenerate success flag.
    p=[]; err=0.; leak=0.
    for t in (0.,.1,.7,1.3,4.8):
        out=np.zeros((D,width),complex)
        lost=0.
        for e in range(width+max(levels)):
            a=np.where((0<=e-levels)&(e-levels<width))[0]
            b=e-levels[a]
            C=U[np.ix_(a,a)]
            eye=np.eye(len(a))
            J=np.block([[C,-root(eye-C@C.conj().T)],[root(eye-C.conj().T@C),C.conj().T]])
            assert np.linalg.norm(J.conj().T@J-np.eye(2*len(a)))<1e-7
            x=probe[a]*wave[b]*np.exp(-1j*t*(levels[a]+b))
            y=J@np.r_[x,0*x]
            out[a,b]=y[:len(a)]
            lost+=realnorm(y[len(a):])
        assert abs(realnorm(out)+lost-1)<1e-12
        p.append(realnorm(P0@out))
        if t==0: err=np.linalg.norm(out-np.outer(target,wave));leak=lost
    assert np.ptp(p)<1e-13
    return p[0],err,leak
for delay in [0.,.7]:
    values=[sweep(n,delay) for n in (16,64,256)]
    assert values[-1][1]<values[0][1]/8
    assert values[-1][2]<values[0][2]/100
    print("reference %.1f, width 256, sector probability %.8f, error norm %.8f, leakage %.8f"%(delay,*values[-1]))
a,b=[sweep(64,t)[0] for t in (0,.7)]
assert abs(a-b)>.01
print("Finite matrix test. Changing flight time alone leaves the answer invariant.")
