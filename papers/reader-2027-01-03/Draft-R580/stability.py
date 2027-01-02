"""Finite contacts, bounded pulses and gap compression. Model calculations only."""
from math import asin, cos, pi, sin, sqrt
from itertools import product
import numpy as np
from numpy.linalg import norm
from scipy.linalg import block_diag, expm

rng = np.random.default_rng(580131)
X = np.array([[0, 1], [1, 0]], complex)
Z = np.diag([1., -1.])
Y = -1j*Z@X

def herm(n):
    h = rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n))
    h = h + h.conj().T
    return h/op(h)

def op(x): return norm(x, 2)
def rms(x): return norm(x)/sqrt(len(x))
def comm(x, y): return x@y - y@x
def word(a, b, s):
    r = expm(.5j*pi*a)
    t = expm(1j*s*b)
    return r@t@r.conj().T@t
def joined(a, b):
    return np.kron(a,np.eye(len(b))) + np.kron(np.eye(len(a)),b)
def alpha(d,k):
    return k**(d/2)/sum(k**(i/2) for i in range(d))
def cone(a,b,d,M,z):
    """Test the full operator-to-geometry step with supplied echo bound z."""
    n=len(a)
    I=np.eye(n)
    u=M-1
    s=pi/(2*d*M)
    assert 1<=M<=2 and max(op(a),op(b))<=M+1e-12
    L=M/sin(s*M)*z
    t=2*u*M+L
    v=(M+1)*(u*M+L)
    h=2*M*v
    r=sqrt(2)*(1+2*M*M)*v
    w,f=np.linalg.eigh(a)
    P=(f*(w*w>=.5))@f.conj().T
    for i,j in [(a,b),(b,a)]:
        W=word(i,j,s)
        assert op(W-I)<=z+1e-10
        R=expm(.5j*pi*i)
        assert rms(R@j@R.conj().T+j)<=L+1e-10
        assert rms(i@j+j@i)<=t+1e-10
        assert rms((i@i-I)@j)<=v+1e-10
        assert rms(i@i-j@j)<=h+1e-10
        assert rms(i@i@i-i)<=(1+2*M*M)*v+1e-10
        assert rms(comm(P,i))<=2*M*(r+h)+1e-10
    assert rms(a@a-P)<=r+1e-10
    for x in np.linspace(0,pi,13):
        C=cos(x)*a+sin(x)*b
        assert rms(C@C-P)<=r+h+t/2+1e-10
    return r+h+t/2

for d,n in product(range(1,5),range(3,9)):
    zero=np.zeros((n-2,n-2))
    for scale in [0.,1e-7,1e-4,.05,.4]:
        a=block_diag(X,zero)+scale*herm(n)
        b=block_diag(Y,zero)+scale*herm(n)
        M=max(1.,op(a),op(b))
        s=pi/(2*d*M)
        z=max(op(word(i,j,s)-np.eye(n)) for i,j in [(a,b),(b,a)])
        cone(a,b,d,M,z)
print('120 perturbed active/silent matrix pairs passed the rounded-square inequalities')

# Check the two spectral separation estimates directly for arbitrary transfer gates.
for d in range(1,6):
    for _ in range(12):
        U=expm(1j*herm(2*d))
        mem=np.sort(rng.uniform(-pi+pi/d,pi-pi/d,d))
        w=rng.uniform(.01,pi/d)
        phase=np.diag(np.exp(1j*np.r_[mem+w,mem]))
        G=np.diag(np.r_[mem+w,mem])
        for j in range(d):
            bad=op(U[d:d+j+1,j:d])
            assert bad<=sqrt(d-j)*op(comm(phase,U))/(2*sin(w/2))+1e-11
            assert bad<=op(comm(G,U))/w+1e-11
print('180 unitary and Hermitian separation tests passed')

# A converter swapping slightly different Pauli doublets, with a retained failure branch.
d=2
ep=.01
P=np.diag([1.,1.,0.,0.])
swap=np.eye(4)[[2,3,0,1]]
U=np.kron(sqrt(ep)*np.eye(4)+1j*sqrt(1-ep)*swap,np.eye(d))
c1,c2=1.000001,.999998
a,b=c1*X,c2*Z
A=block_diag(a,X)
B=block_diag(b,Z)
GA=joined(A,1e4*Y)
GB=joined(B,-2e4*X)
rho=np.kron(P/2,np.diag([.7,.3]))
after=U@rho@U.conj().T
leak=np.trace(np.kron(P,np.eye(d))@after).real
assert abs(leak-ep)<1e-12
eta=max(op(comm(GA,U)),op(comm(GB,U)))
assert abs(eta-sqrt(1-ep)*2e-6)<1e-10
gap=alpha(d,.5)-sqrt(ep)
M=1+eta/gap
s=pi/(2*d*M)
etaW=(pi+2*s)*eta
z=sqrt(d)*etaW/gap
cert=cone(a,b,d,M,z)
assert M>=max(c1,c2) and M<2
phasebound=2/pi*asin(min(1,z/(2*sin(s*c2))))
assert abs(c1-1)<=phasebound
assert abs(op(word(a,b,s)-np.eye(2))-2*abs(cos(pi*c1/2)*sin(s*c2)))<1e-11
print('Perturbed doublets, leakage %.3f, mixed-input threshold %.8f, residual %.9f'%(ep,alpha(d,.5)**2,eta))
print('Spectral bound %.9f, normalized square error <= %.8f, directional speed error <= %.9f'%(M,cert,phasebound))

# Same pure input now covered by two orbit preparations.
v=np.array([1.,0.])
r=expm(.5j*pi*a)
f=(np.outer(v,v)+r@np.outer(v,v)@r.conj().T)/2
k=np.linalg.eigvalsh(f)[0]
gap2=alpha(d,k)-sqrt(ep)-.5*pi*eta
assert 0<gap2<=gap
M2=1+eta/gap2
z2=sqrt(d)*(pi+pi/(d*M2))*eta/gap2
print('Pure orbit frame lower bound %.9f, square error <= %.8f'%(k,cone(a,b,d,M2,z2)))

# Finite displacement contact. Here the exchange gate is fixed in momentum.
T=joined(A,.2*Y)
eta0=op(comm(T,U))
for h in [1e-2,1e-4,1e-6]:
    forward=expm(1j*h*T)
    measured=op(comm(forward,U))/h
    upper=measured+h*op(T)**2
    assert eta0<=upper+1e-11
    print('Displacement %.0e, direct residual %.9f, inferred upper %.9f'%(h,eta0,upper))

# Exact ladder obstruction. The first d-1 transfers need no leakage at all.
for d in range(2,13):
    lab=np.arange(2*d)
    for j in range(d-1):
        lab[j],lab[d+j+1]=lab[d+j+1],lab[j]
    T=joined(np.diag([1.,0.]),np.diag(np.arange(d)))
    assert op(comm(T,np.eye(2*d)[lab]))==0
    assert all(lab[j]==d+j+1 for j in range(d-1)) and lab[d-1]==d-1
print('11 exact memory ladders hide a mismatch for d-1 uses and fail on use d')

# Check compression across widely separated memory bands and the moment identity.
for d in range(1,7):
    for _ in range(20):
        x=np.diag([0.,0.,-1.,.4])
        ys=np.cumsum(rng.choice([.02,.33,2.0001,20.,200.],size=d))
        ys-=ys[0]
        yp=np.r_[0.,np.cumsum(np.minimum(np.diff(ys),2))]
        Z0=joined(x,np.diag(ys))
        G=joined(x,np.diag(yp))
        tau=np.eye(d)/d
        R=np.diag([0.,0.,.3,.7])
        N=9
        W=2*(d-1)
        leaks=[]
        errs=[]
        stored=[tau]
        for j in range(N):
            U=expm(1j*herm(4*d))
            errs.append(op(comm(U,Z0)))
            assert op(comm(U,G))<=d*errs[-1]+1e-10
            after=U@np.kron(R,tau)@U.conj().T
            leaks.append(np.trace(after[2*d:,2*d:]).real)
            tau=np.einsum('iaib->ab',after.reshape(4,d,4,d))
            stored.append(tau)
        k=np.diag(yp)
        mu=np.mean([np.trace(t@k).real for t in stored[:-1]])
        assert abs(sum(np.trace(t@(k-mu*np.eye(d))) for t in stored[:-1]))<1e-10
        upper=W*W/N+(1+2*W)*np.mean(leaks)+2*(1+W)*d*np.mean(errs)
        assert np.trace(R@x@x).real<=upper+1e-11
print('1080 compressed memory commutators and 120 moment telescopes checked')

# A nonvacuous long-run obstruction from the double commutator witness.
for d in (2,3,5,10):
    N=1000
    e=1e-4
    etaX=1e-6
    c=1-4*(d-1)**2/N-(4*d-3)*e
    allowed=2*d*(2*d-1)*etaX/c
    assert c>0 and allowed<.001
    print('Long run d=%d, 1000 uses, witness size <= %.9f'%(d,allowed))
