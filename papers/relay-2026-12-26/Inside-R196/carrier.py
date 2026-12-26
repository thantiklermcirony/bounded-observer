"""R196: two-band protection, a local moving write and the independent control."""
import numpy as np
from math import sqrt

lam=.5
h=.18
def band(p,s=0,h=h):
    return 6-2*np.cos(p)+s*h

def bath(p,k):
    return 6-np.cos(p-k)-.5*np.cos(k)

def block(p,k,s=0,h=h,detune=0.):
    E=band(p,s,h)
    K=bath(p,k)
    n=len(k)
    v=lam*(K-E)/sqrt(n)
    H=np.diag(np.r_[E+lam**2*(K.mean()-E)+detune,K])
    H[0,1:]=v
    H[1:,0]=v
    return E,H
def code(n):
    return np.r_[1.,-lam*np.ones(n)/sqrt(n)]/sqrt(1+lam**2)

for n in (9,20,57):
    k=np.arange(n)*(2*np.pi/n)
    D=code(n)
    for j in range(48):
        p=2*np.pi*j/48
        for s in (0,1):
            for gap in (.08,.18,.25):
                E,H=block(p,k,s,gap)
                assert np.linalg.norm(H@D-E*D)<1e-13
                assert np.linalg.eigvalsh(H)[0] >= 3.5625-1e-12
                # A bare detuning fails the same eigenvector test.
                _,G=block(p,k,s,gap,detune=.1)
                assert abs(np.linalg.norm(G@D-(D@G@D)*D)-.04)<1e-12
print("864 momentum/clock blocks. Exact dressed eigenvector, lower bound and bare detuning tested.")

# One-dimensional positive-energy extension at fixed total momentum.
# Discretize a relative momentum mode. Center u at zero, not at the cost minimum.
k=np.linspace(-16,16,201)
u=np.exp(-.5*k*k);u=u/np.linalg.norm(u)
for p in (0.,2.,4.,8.,16.,32.,128.,512.):
    bathE=np.hypot(1,p-k)+np.hypot(1,k)
    floor=np.hypot(2,p)
    for s in (0,1):
        E=np.hypot(2,2*p)+s*h
        v=lam*(bathE-E)*u
        H=np.diag(np.r_[E+lam*(u@v),bathE])
        H[0,1:]=v
        H[1:,0]=v
        D=np.r_[1.,-lam*u]/sqrt(1+lam**2)
        assert np.linalg.norm(H@D-E*D)<1e-10
        assert np.linalg.eigvalsh(H)[0]>=.75*floor-h/4-1e-10
    if p in (4,32,512):
        print("P=%d. Lower bound on excess / P = %.7f."%(p,(E-h-floor)/p))

# Program with a moving target. The full pair sector (b,c), a molecule 'a',
# and a separate target y are represented on a finite ring for direct checks.
# T acts on a and puts lambda times it into the b=c diagonal of the pair.
def shift(z,axis):
    return .5*(np.roll(z,1,axis=axis)+np.roll(z,-1,axis=axis))

def code_field(f):
    # axes x,y,source bit,target bit. Pair adds c as axis 1.
    n=len(f)
    g=f/sqrt(1+lam**2)
    pair=np.zeros((n,)+g.shape,complex)
    j=np.arange(n)
    pair[j,j]=-lam*g
    return g,pair

def bare(z,s):
    a,b=z
    j=np.arange(len(a))
    c=b.copy();c[j,j]+=lam*a
    # K = 6 - cos(p_b) - 0.5 cos(p_c)
    # Omega on co-located packets translates both positions together.
    kg=6*c-shift(c,0)-.5*shift(c,1)
    def molecule(w):return (6+s*h)*w-2*shift(w,0)
    def target(w,i):return w-.3*shift(w,i)
    f=molecule(a)+lam*(kg[j,j]-molecule(c[j,j]))
    kg[j,j]-=lam*molecule(a)
    return f+target(a,1),kg+target(b,2)

def apply_gate(x): # swap degenerate message bits when coordinate b (or a) is to the right
    a,b=x
    n=len(a)
    right=np.arange(n)[:,None]>np.arange(n)[None,:]
    return (np.where(right[:,:,None,None],a.swapaxes(-1,-2),a),
            np.where(right[:,None,:,None,None],b.swapaxes(-1,-2),b))

def cross(z,s):return apply_gate(bare(apply_gate(z),s))
def inner(x,y):return sum(np.vdot(a,b) for a,b in zip(x,y))
rng=np.random.default_rng(196)
n=7
def random_state():
    return tuple(rng.standard_normal(shape)+1j*rng.standard_normal(shape)
                 for shape in [(n,n,2,2),(n,n,n,2,2)])
for s in (0,1):
    for trial in range(20):
        f=rng.normal(size=(n,n,2,2))+1j*rng.normal(size=(n,n,2,2))
        actual=cross(apply_gate(code_field(f)),s)
        ideal=apply_gate(code_field((7+s*h)*f-2*shift(f,0)-.3*shift(f,1)))
        assert max(np.linalg.norm(u-v) for u,v in zip(actual,ideal))<2e-12
        x,y=random_state(),random_state()
        assert abs(inner(x,cross(y,s))-inner(cross(x,s),y))<2e-10
print("40 full two-body-plus-target Hermiticity checks and exact code intertwining checks.")
# The finite ring above checks the intertwining identity, not spatial locality at its cut.
# Large wave packets are evolved on the invariant code and kept far from the cut.
n=1024
x=np.arange(n)-n//2
p=2*np.pi*np.fft.fftfreq(n)
def packet(center,p0):
    z=np.exp(-((x-center)/24.)**2+1j*p0*x)
    return np.fft.fft(z/np.linalg.norm(z))
f=packet(-120,np.pi/2)
g=packet(120,-np.pi/2)
def read(t):
    l=np.fft.ifft(f*np.exp(-1j*t*band(p)))
    r=np.fft.ifft(g*np.exp(-1j*t*(1-.3*np.cos(p))))
    lp,rp=np.abs(l)**2,np.abs(r)**2
    assert lp[np.abs(x)>450].sum()+rp[np.abs(x)>450].sum()<1.e-17
    return lp@x, rp@x, lp @ (np.cumsum(rp)-rp)
for t in (0,50,100,150,200):
    a,b,q=read(t)
    print("Time %3d. Carrier %.2f, target %.2f, order-swapped weight %.12f."%(t,a,b,q))
    if t==0:assert q<1e-16
    if t>=150:assert q>1-1e-8
    if t>=200:assert q>1-1e-12
# The two clock components share their spatial evolution exactly.
for t in np.linspace(0,200,100):
    an=np.exp(-1j*band(p,0)*t)
    bn=np.exp(-1j*band(p,1)*t)
    assert np.linalg.norm(f*(bn-an*np.exp(-1j*h*t)))/np.linalg.norm(f)<5.e-13

def green(z,p,detune=0.):
    A=np.sqrt(1.25+np.cos(p))
    m=1/(np.sqrt(z-6-A)*np.sqrt(z-6+A))
    d=z-band(p)
    return 1/((1+lam**2)*d-detune-lam**2*d*d*m)
p0=np.pi/2
for n in (100,300):
    k=np.arange(n)*2*np.pi/n
    for e in (5.8,6.,6.1):
        for eta in (.4,.7):
            z=e+1j*eta
            E,H=block(p0,k,detune=.12)
            G=np.linalg.inv(z*np.eye(n+1)-H)[0,0]
            assert abs(G-green(z,p0,.12))<1e-11
for eta in (.01,.0001,.000001):
    def peak(e):
        G=green(e+1j*eta,p0)
        return eta/(1/G).imag
    print("Resolution %g. Best port score at center %.6f, shifted by 0.1 %.6f."%
          (eta,peak(6.),peak(6.1)))
assert abs(peak(6.)-.8)<1.e-6 and peak(6.1)<.00046
