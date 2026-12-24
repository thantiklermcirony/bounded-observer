"""Comparison packet, derivative and noncommuting residual tests. No experimental data."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import solve_sylvester
from scipy.integrate import quad
lam=8192
marker=1.46
m0=2002
def packet(n,k):
    q=np.arange(-n//2,n//2)*8./n
    good=abs(q-.5)<.02
    v=q[good]
    f=np.cos(np.pi*(v-.5)/.04)
    f=f/np.linalg.norm(f)
    nodes,weights=leggauss(180)
    D=128*np.exp(36*(1+nodes[:,None]))
    t=D*D+2*D*m0
    e=lam**2*(4+v*v)
    e0=lam**2*4.25
    C=np.sqrt(2/(3*k))
    phase=C*36*(weights@((e-e0)/(np.sqrt(t+e)+np.sqrt(t+e0))))
    a=np.zeros(n,complex)
    a[good]=(-1j/(v-1j))*f*np.exp(-1j*phase)
    r=(np.arange(n)-n//2)*np.pi/(4*lam)
    prob=np.abs(np.fft.fftshift(np.fft.ifft(np.fft.ifftshift(a),norm='ortho')))**2
    z=np.sum(prob)
    assert abs(z-np.sum(f*f/(1+v*v)))<1e-12
    p=np.sum(prob*(.5+.5*np.tanh(lam*(r-marker)))**2)
    return z,p,.5+(1-2*p)/np.pi
for k in [.8,.4]:
    c=np.sqrt(2/(3*k))
    pos=quad(lambda u:c*lam*.5/np.sqrt(lam**2*4.25+2*128*np.exp(u)*m0+(128*np.exp(u))**2),0,72)[0]
    assert abs(pos-marker)>.249
    print('k %.1f integrated center %.8f'%(k,pos))
    a,b=[packet(n,k) for n in (131072,262144)]
    for n,v in [(131072,a),(262144,b)]:
        print('grid %6d  z %.8f  P11 %.8f  positive side %.8f'%((n,)+v))
    assert max(abs(x-y) for x,y in zip(a,b))<2e-7
    assert (b[1]<.015 if k==.8 else b[1]>.765)

rng=np.random.default_rng(121)
I=np.eye(7)
def psd():
    x=rng.normal(size=(7,7))+1j*rng.normal(size=(7,7))
    return x.conj().T@x/7
def root(h):
    x,v=np.linalg.eigh(h)
    return (v*np.sqrt(x))@v.conj().T
def checksmall(h):
    assert np.linalg.norm(h)<1e-9
for j in range(256):
    d=rng.uniform(.1,3.)
    a,m=psd(),psd()
    p=rng.normal(size=7)
    assert np.linalg.norm(a@m-m@a)>.001
    x=root(a+d*d*I+2*d*m)
    b=root(a+d*d*I+2*d*I)
    delta=m-I
    checksmall(x-b-solve_sylvester(x,b,2*d*delta))
    # The early estimate requires commutation on support. The late one does not.
    checksmall((x+d*I)@(x-d*I-m)-a+(x-d*I)@m)
    n=np.linalg.norm
    assert n((x-d*I-m)@p)<=(n(a@p)+n(m@m@p))/(2*d)+n(a@m@p)/(4*d*d)
    checksmall(2*d*(x-d*I-m)-a+(x-d*I)@(x-d*I))
print('256 noncommuting seven-level matrix tests passed')
