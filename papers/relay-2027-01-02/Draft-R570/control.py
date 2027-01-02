"""Controller under a compact rotation algebra and two clock tests."""
import numpy as np
from scipy.linalg import expm,block_diag
from math import sqrt,pi
if not __debug__:raise RuntimeError('enable assertions')
I=np.eye
A=lambda x:x.conj().T
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
def close(a,b):
    assert np.linalg.norm(a-b)<3.e-9
def generators(j):
    m=np.arange(-j,j+1)
    s=np.diag(np.sqrt(j*(j+1)-m[:-1]*(m[:-1]+1)),-1)
    return [(s+s.T)/2,(s-s.T)/(2j),np.diag(m)]
def rank(items):
    gen=[]
    for item in items:
        v=item.astype(complex)
        for _ in range(2):
            for z in gen:v-=np.vdot(z,v).real*z
        if np.linalg.norm(v)>1.e-8:gen.append(v/np.linalg.norm(v))
    i=0
    while i<len(gen):
        g=gen[i]
        for h in gen[:i]:
            v=1j*(g@h-h@g)
            for _ in range(2):
                for z in gen:v-=np.vdot(z,v).real*z
            if np.linalg.norm(v)>1.e-8:gen.append(v/np.linalg.norm(v))
        i+=1
    return len(gen)
L=[block_diag(x,y) for x,y in zip(generators(.5),generators(1))]
r1=rank(L)
r2=rank(L+[a@b+b@a for a in L for b in L])
r3=rank([np.kron(t,z) for t in [I(5)]+L for z in [X,Y,Z]])
assert (r1,r2,r3)==(3,12,50)
print('Spin 1/2 plus spin 1. Linear, quadratic with one center, and spin-assisted ranks',r1,r2,r3)
rng=np.random.default_rng(570)
for t in (1,2,5,8,13,25):
    gates=[np.linalg.qr(rng.standard_normal((3,3))+1j*rng.standard_normal((3,3)))[0] for _ in range(t)]
    V=[I(3)]
    H=np.zeros((3*(t+1),)*2,complex)
    for i,g in enumerate(gates):
        V.append(g@V[-1]);H[3*i+3:3*i+6,3*i:3*i+3]=g*sqrt((i+1)*(t-i))/t
    H=H+A(H)
    W=block_diag(*V)
    bare=np.diag([sqrt((i+1)*(t-i))/t for i in range(t)],1)
    bare=np.kron(bare+bare.T,I(3))
    close(H,W@bare@A(W))
    close(expm(-1j*pi*t*H/2)[-3:,:3],(-1j)**t*V[-1])
    close(expm(-H)[:3,:3],expm(-bare)[:3,:3])
    history=np.vstack(V)/sqrt(t+1)
    B=np.diff(I(t+1),axis=0)
    close(W@np.kron(B.T@B,I(3))@A(W)@history,0)
print('Six clock lengths. Same open returns, correct endpoint program, and stationary kernel.')
# The preserved subspace and a single swap into a different sector.
psi=np.array([1.,0.,0.,0.])
mark=np.kron(X,I(2))
P=block_diag(np.diag([2.,.5]),expm(-X))
Q=block_diag(np.diag([2.,.5]),I(2))
for i in range(9):close(np.linalg.matrix_power(P,i)@psi,np.linalg.matrix_power(Q,i)@psi)
assert np.linalg.norm(P@mark@psi-Q@mark@psi)>.9
print('Nine unmarked returns agree. One swap distinguishes the extensions.')
