"""Finite mode checks of even pair reconstruction and a velocity-bin failure case."""
from math import sqrt,exp,cosh,sinh,factorial
import numpy as np
rng=np.random.default_rng(210)
for case in range(150):
    c=rng.normal(size=7)
    s=rng.normal(size=7)
    c=np.r_[c,c]
    s=1j*np.r_[s,-s]
    c*=rng.uniform(.2,1.7)/np.linalg.norm(c)
    s*=rng.uniform(.2,1.7)/np.linalg.norm(s)
    C=np.vdot(c,c).real
    S=np.vdot(s,s).real
    z=np.vdot(c[:7],s[:7])
    D=cosh(C)+cosh(S)-2
    P2=(C*C+S*S)/(2*D)
    N=(C*sinh(C)+S*sinh(S))/D
    wave=np.outer(c,c)+np.outer(s,s)
    split=2*np.linalg.norm(wave[:7,7:])**2/np.linalg.norm(wave)**2
    assert abs(split-(.5-4*(z*z).real/(C*C+S*S)))<1e-12
    assert .5-1.e-12<=split<=1.+1.e-12
    # Sum full coherent-state matrix elements of the count product.
    labels=np.stack([0*c,1j*c,-1j*c,1j*s,-1j*s])
    weights=np.array([-2,exp(C/2)/2,exp(C/2)/2,exp(S/2)/2,exp(S/2)/2])/sqrt(D)
    def mat(x):return x.conj()@x.T
    IP=mat(labels)
    a=IP.diagonal().real
    B=np.outer(weights,weights)*np.exp(IP-(a[:,None]+a[None,:])/2)
    plus=mat(labels[:,:7]);minus=mat(labels[:,7:])
    nl=np.sum(B*plus).real;nr=np.sum(B*minus).real
    joint=np.sum(B*plus*minus).real
    assert abs(B.sum()-1)<1e-11 and abs(nl-N/2)+abs(nr-N/2)<1e-11
    correction=(C*C*(cosh(C)-1)+S*S*(cosh(S)-1))/(4*D)
    recovered=(joint-correction)/P2
    assert abs(split-recovered)<1e-10
    gl,gr=rng.uniform(.2,3,2)
    assert abs((N*N*gl*gr*joint/(4*gl*nl*gr*nr)-correction)/P2-split)<1e-10
    assert abs(sum((C**n+S**n)/factorial(n) for n in range(2,48,2))/D-1)<1e-11
print('150 direct two-particle projections matched full coherent readouts and the tail correction.')
print('Two independent arm gains cancelled in the split ratio in every case.')
# Build synthetic limiting readings before forming ratios for a different speed or gain.
p=rng.normal(size=(4096,3))
sq=(p*p).sum(1)
m=1.85
n=rng.random(len(sq))
for speed,gain in [(1.,1.),(.85,1.),(1.,1.06)]:
    e=np.sqrt(m*m+speed**2*sq)
    v2=speed**4*sq/e**2
    estimates=[]
    for centre in [.1,.3,.5]:
        w=n*np.exp(-.27*sq)*np.exp(-180*(v2-centre)**2)
        estimates.append(sqrt(gain*gain*np.dot(w,e*(1-v2))/np.sum(w/e)))
    if speed==1:
        assert max(abs(s-m*gain) for s in estimates)<1.e-12
    else:
        assert np.ptp(estimates)>.08
    print('speed %.2f   relative gain %.2f   apparent masses'% (speed,gain),*(f'{s:.6f}' for s in estimates))
print('A relative gain error can bias all three mass bins equally.')
