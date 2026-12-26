"""R197. Autonomous clock preparation and phase capture. NumPy only."""
import numpy as np
from math import pi, sqrt, sin

rng=np.random.default_rng(197)
def zrand(shape):
    return rng.normal(size=shape)+1j*rng.normal(size=shape)

def arm(k,L):
    h=2*sin(pi/L)
    q=np.arccos(np.cos(k)+h/2)
    A=(1-np.cos(k)*np.cos(q))/(np.sin(k)*np.sin(q))
    t=np.exp(-1j*k*L)/(np.cos(q*L)-1j*A*np.sin(q*L))
    return q,t

# Match (psi_{L+1},psi_L) and (psi_1,psi_0) independently.
def transfer(k,L):
    M=np.array([[2*(np.cos(k)+sin(pi/L)),-1],[1,0]])
    F=np.linalg.matrix_power(M,L)
    u=np.array([np.exp(1j*k),1.])
    t,r=np.linalg.solve(np.column_stack([np.exp(1j*k*L)*u,-F@u.conj()]),F@u)
    return t,r

worst=1.
for L in (18,24,36,60,120,300,600,1200):
    for k,bit in [(pi/2,1),(pi/6+pi/L,0)]:
        q,t=arm(k,L)
        assert abs(t-(-1)**bit)<1.e-10
        kgrid=k+np.linspace(-.003,.003,601)
        qgrid,tgrid=arm(kgrid,L)
        for v in [kgrid,qgrid]:
            assert (np.abs(.8-2*np.cos(v))<1.25*np.cos(v/2)).all()
            assert (2*np.sin(v)>.625).all()
        p=abs(1+(-1)**bit*tgrid)**2/4
        if L==18:
            worst=min(worst,p.min())
            assert worst>.994
        for j in range(0,601,30):
            t2,r=transfer(kgrid[j],L)
            assert abs(t2-tgrid[j])<1.e-9 and abs(abs(t2)**2+abs(r)**2-1)<1.e-9
print("16 exact resonant readings and 336 independent transfer checks.")
print("L=18. Sampled worst correct probability over two bands: %.7f."%worst)

# Equivalent lead amplitudes in a fixed two-dimensional basis.
H=np.array([[1,1],[1,-1.]])/sqrt(2)
S=np.kron(np.kron(np.array([[0,1],[1,0]]),H),np.eye(2))
SWAP=np.eye(8).reshape(2,2,2,8).swapaxes(1,2).reshape(8,8)
R=SWAP@S
assert np.allclose(R.T@R,np.eye(8))
def hop(f,axis):
    a=np.moveaxis(f,axis,0)
    y=np.zeros_like(a)
    y[:-1]+=a[1:]
    y[1:]+=a[:-1]
    return np.moveaxis(y,0,axis)
def dress(v,sign):
    # A and B with state (active,branch,memory), C scalar.
    a,b=(t.copy() for t in v)
    j=np.arange(len(a))
    x,y=a[:,4:].copy(),b[j,j,4:].copy()
    a[:,4:]=(2*x+sign*y)/sqrt(5)
    b[j,j,4:]=(-sign*x+2*y)/sqrt(5)
    return a,b
def physical(v,L):
    a,b=dress(v,-1)
    h=2*sin(pi/L)
    diag=np.array([0.]*6+[h,h])
    u=(6+diag)*a-hop(a,0)
    for m,U in [(1,S),(L+1,R)]:
        u[m+1]+=(np.eye(8)-U)@a[m]
        u[m]+=(np.eye(8)-U.T)@a[m+1]
    y=(5.2+diag)*b-.3125*(hop(b,0)+hop(b,1))
    return dress((u,y),1)
def encode(f,L):
    n=len(f)
    a=np.zeros((n,8),complex)
    a[:2,[0,2]]=f[:2]@H
    a[2:L+2,[4,6]]=f[2:L+2]
    a[L+2:,[0,1]]=f[L+2:]@H
    return dress((a,np.zeros((n,n,8),complex)),1)
def ip(v,w):return sum(np.vdot(x,y) for x,y in zip(v,w))
for L in (18,24,36):
    n=L+4
    for _ in range(8):
        f=zrand((n,2))
        u=6*f-hop(f,0)
        u[2:L+2,1]+=2*sin(pi/L)*f[2:L+2,1]
        v=physical(encode(f,L),L)
        assert max(np.linalg.norm(a-b) for a,b in zip(v,encode(u,L)))<1.e-12
        x,y=[(zrand((n,8)),zrand((n,n,8))) for i in range(2)]
        assert abs(ip(x,physical(y,L))-ip(physical(x,L),y))<1.e-9
        assert ip(x,physical(x,L)).real>=3.95*ip(x,x).real
print("24 full molecule, pair and meter sector checks of Hermiticity and reduction.")

# Independent finite packet propagation by a Chebyshev expansion.
# Nodes are midpoint cosines. Use the FFT of the even sample extension.
def step(u,h):
    v=np.empty_like(u)
    v[:]=h*u
    v[1:]-=u[:-1]
    v[:-1]-=u[1:]
    return v
def evolve(u,h,t):
    B=2+np.max(h)
    N=int(1.3*t*B)+100
    theta=(np.arange(N)+.5)*pi/N
    y=np.exp(-1j*t*B*np.cos(theta))
    coeff=np.fft.fft(np.r_[y,y[::-1]])[:N]*np.exp(-.5j*pi*np.arange(N)/N)/N
    coeff[0]/=2
    a,b=u,step(u,h)/B
    out=coeff[0]*a+coeff[1]*b
    for c in coeff[2:]:
        a,b=b,(2/B)*step(b,h)-a
        out+=c*b
    assert abs(np.vdot(out,out).real-1)<1.e-9
    assert abs(np.vdot(out,step(out,h))-np.vdot(u,step(u,h)))<1.e-9
    return out

L=900
x=np.arange(-3*L,4*L)
inside=(x>0)&(x<=L)
right=x>L
h=np.zeros((len(x),2))
h[inside,1]=2*sin(pi/L)
for k,bit in [(pi/2,1),(pi/6+pi/L,0)]:
    u=np.exp(-((x+L/2)/70)**2+1j*k*x)
    u=np.stack((u,u),axis=1)/np.linalg.norm(u)/sqrt(2)
    assert np.linalg.norm(u[x>0])<1.e-10
    u[x>0]=0
    u/=np.linalg.norm(u)
    t=L/(2*sin(k))
    v=evolve(u,h,t)
    prob=np.vdot(v[inside],v[inside]).real
    coh=2*np.vdot(v[inside,0],v[inside,1])
    assert prob>.999 and abs(coh-(-1j if bit else -1))<.06
    w=evolve(u,h,2*t)
    reg=w[right]@H
    correct=np.vdot(reg[:,bit],reg[:,bit]).real
    assert correct>.99
    print("L=900. Bit %d. Midway weight %.6f, coherence %+.4f%+.4fi, capture %.6f."%
          (bit,prob,coh.real,coh.imag,correct))
for _ in range(100):
    a,b=zrand((2,3))
    a/=np.linalg.norm(a);b/=np.linalg.norm(b)
    ejected=np.linalg.norm(2*(a-b)/5)**2
    assert ejected+1.e-14>=8/25*(1-abs(np.vdot(a,b)))
print("100 local marking bounds checked. Orthogonal tags eject 0.320000.")
