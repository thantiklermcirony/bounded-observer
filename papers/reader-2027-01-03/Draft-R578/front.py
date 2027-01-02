"""Checks for the scalar recurrence and propagation calculation. Python + NumPy."""
from itertools import product
from math import acosh, cosh, sinh, sqrt, pi, log
import numpy as np
if not __debug__:
    raise RuntimeError("Enable assertions")
rng=np.random.default_rng(57802)
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
J=np.eye(4,dtype=complex)
O=0*I
P=np.ones((2,2))/2
g=np.kron(np.ones(2),np.eye(2).reshape(-1))/2
axes=(X,Y,Z)
def near(x,y,eps=2.e-10):
    assert np.max(abs(x-y))<eps,(x,y)
def adj(x):
    return x.conj().T
def rot(A,t):
    return np.cos(t)*I+1j*np.sin(t)*A
def U(k):
    a,b,c=(rot(A,t) for A,t in zip(axes,k))
    return np.block([[O,a@b@c],[c@b@a,O]])
def pair(k,a):
    F=U(k)
    G=np.linalg.inv(F)
    H=1j*sqrt(1-a*a)*J
    return np.block([[a*F,H],[H,a*G]])
def rate(a,l):
    return acosh(1-a*a+a*a*np.prod(np.cosh(l)))
def rad(a,r):
    def deriv(l):
        t=l/sqrt(3)
        return a*a*sqrt(3)*cosh(t)**2*sinh(t)/sinh(rate(a,np.full(3,t)))
    lo,hi=0.,25.
    for _ in range(80):
        m=(lo+hi)/2
        if deriv(m)<r:lo=m
        else:hi=m
    return r*m-rate(a,np.full(3,m/sqrt(3)))
def measure(k,a):
    w=pair(k,a)
    t=w@w
    d=a*a*np.prod(np.cos(2*k))-(1-a*a)
    near((t+np.linalg.inv(t))/2,d*np.eye(8),1.e-8)
    return 2*log(np.max(abs(np.linalg.eigvals(w))))
for a in (1.,.8,.3):
    for _ in range(80):
        l=rng.uniform(-1,1,3)
        k=rng.uniform(-pi,pi,3)
        R=rate(a,l)
        assert measure(k-.5j*l,a)<R+1.e-9
        near(measure(np.array([pi/2,0,0])-.5j*l,a),R,1.e-9)
    print('travel %.1f, radial exponent at v=1.1 is %.9f, at corner %.9f'%(a,rad(a,1.1),log(4/a**2)))
print('240 complex matrix exponents obeyed the bound with equality at the supplied tilt centre.')
# Check the Jensen bound for unrelated symmetric finite marks.
for _ in range(600):
    v=rng.integers(-3,4,(9,4))
    p=rng.random(len(v));p/=p.sum()
    k,l=rng.uniform(-1,1,(2,4))
    d=p@np.cos(v@(k+.5j*l))
    h=acosh(p@np.cosh(v@(.5*l)))
    assert abs(np.arccos(d).imag)<h+1e-10
print('600 non-product four-dimensional support tests passed.')
# Direct site evolution on an unwrapped window of a finite torus.
L=24
sx,sy,sz=np.indices((L,L,L))
sA=(-1.)**((sx+sy)//2)
sB=(-1.)**((sy+sz)//2)
A=np.block([[Y,O],[O,X]])
B=np.block([[Z,O],[O,Y]])
signs=list(product([-1,1],repeat=3))
edges={}
for r in signs:
    i,j,k=r
    H=(I+i*X)@(I+j*Y)@(I+k*Z)/8
    edges[r]=np.block([[O,H],[adj(H),O]])
def step(w,a,angle):
    v=1j*sqrt(1-a*a)*(np.cos(angle)*sA[...,None]*(w@A.T)+np.sin(angle)*sB[...,None]*(w@B.T))
    for r,h in edges.items():
        v+=a*np.roll(w@h.T,r,(0,1,2))
    return v
def scalar(w,a):
    v=-(1-a*a)*w
    for r in signs:
        v+=a*a*np.roll(w,tuple(2*i for i in r),(0,1,2))/8
    return v
for a,angle in [(1.,0.),(.8,0.),(.8,.46)]:
    z=np.zeros((L,L,L,4),complex)
    psi=rng.normal(size=4)+1j*rng.normal(size=4)
    z[0,0,0]=psi/np.linalg.norm(psi)
    waves=[z]
    for n in range(1,11):
        v=step(waves[-1],a,angle)
        near(np.sum(abs(v)**2),1.)
        if n>=4:near(v,2*scalar(waves[-2],a)-waves[-4])
        for r in signs:
            h=edges[r]
            expected=a**(2*n)*4**(1-n)*np.sum(abs(h@z[0,0,0])**2)
            near(np.sum(abs(v[tuple(i*n for i in r)])**2),expected,1e-14)
        waves.append(v)
    test=.5*(1+np.vdot(z,waves[4]).real)-2*np.vdot(scalar(z,a),waves[2]).real+np.sum(abs(scalar(z,a))**2)
    near(test,0.)
print('24-cell period, 3 launches through 10 ticks. Zero defects, spatial recurrences and all 240 corner probabilities passed.')
# Four anticommuting axes versus a calibrated three-axis subspace.
L4=[np.kron(Z,u) for u in axes]+[np.kron(X,I)]
v=np.kron(np.array([1,0]),np.eye(2).reshape(-1))/sqrt(2)
F=[np.kron(h,I) for h in L4]
def read(f):return np.vdot(F[2]@f,F[0]@F[1]@f).imag
near(read(v),1.)
near(read(F[3]@v),-1.)
print('Four-axis countercheck. Initial triple +1, transverse preparation -1.')
# A longer-range walk identical at the quarter-turn grid with faster visible motion.
def alt(k):
    return U(k)@np.kron(P+np.exp(4j*k[1])*(I-P),I)
for s in product(range(4),repeat=3):
    k=np.array(s)*pi/2
    near(alt(k),U(k))
# Matrix-element finite derivative on each eigenstate, with pilot visibility.
def readings(k):
    v=alt(k)
    h=1.e-6
    d=np.array([0,h,0])
    generator=-1j*(alt(k+d)-alt(k-d))@adj(v)/(2*h)
    eig,vec=np.linalg.eig(v)
    assert min(abs(a-b) for i,a in enumerate(eig) for b in eig[i+1:])>1.e-3
    return sorted([(np.vdot(f,generator@f).real,np.vdot(f,np.kron(P,I)@f).real/2) for f in vec.T])
near(np.array([x for x,p in readings(np.array([0.,.31,0.]))]),np.array([-1,1,3,5]),1.e-8)
fast=readings(np.array([.12,.31,.02]))[-1]
assert fast[0]>4.8 and fast[1]>1.e-5
print('64 quarter-turn settings match. At (0.12,0.31,0.02), fast y velocity %.7f with pilot weight %.8f.'%fast)
