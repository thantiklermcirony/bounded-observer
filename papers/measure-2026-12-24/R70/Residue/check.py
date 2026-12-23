"""Finite causal relay. No fitting or postselection. Inputs are ideal clock sectors."""
import math
from itertools import product
from fractions import Fraction as F
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")
rng = np.random.default_rng(70461)
tol = 2e-12
def close(x,y):
    assert np.max(np.abs(np.asarray(x)-np.asarray(y))) < tol
def unitary(U):
    close(U.conj().T@U,np.eye(len(U)))
def rand(*shape):
    z = rng.normal(size=shape)+1j*rng.normal(size=shape)
    return z/np.linalg.norm(z)

# Sites A, B, carrier M, pointer P. Each is a physical two-state factor.
# Logical 0 means the excitation is at B. P is degenerate.
bits=list(product([0,1], repeat=4))
I=np.eye(16,dtype=complex)
def basis(a,b,m,p):
    return I[:,bits.index((a,b,m,p))]
def K(q,p):
    return basis(q,1-q,0,p)
Q=np.diag([a+b+m for a,b,m,p in bits])
def send(u):
    # u is the TRANSMITTED amplitude. Orthogonal rotation in the AM sector.
    v=math.sqrt(max(0,1-u*u))
    cols=[]
    for a,b,m,p in bits:
        x=basis(a,b,m,p)
        if a!=m:
            x=v*x+(a-m)*u*basis(m,b,a,p)
        cols.append(x)
    return np.column_stack(cols)
def read_here(flip_vacuum=False):
    cols=[]
    for a,b,m,p in bits:
        if b+m==1: x=basis(a,1-p,p,m)
        elif b+m==0 and flip_vacuum: x=basis(a,b,m,1-p)
        else: x=basis(a,b,m,p)
        cols.append(x)
    return np.column_stack(cols)
def phase(t):
    return np.diag([np.exp(-1j*t*m) for a,b,m,p in bits])
U=send(1.)
V=read_here()
A=U.conj().T@V@U
for W in (U,V,A,read_here(True),phase(1.37)):
    unitary(W)
    close(Q@W,W@Q)
for q,p in product([0,1],repeat=2):
    close(A@K(q,p),K(p,q))
    close(V@U@K(q,0),K(0,q))
# Include a common reference entangled with both inputs and two known path phases.
for _ in range(35):
    x=rand(2,2,5)
    before=sum(np.outer(K(q,p),x[q,p]) for q,p in product([0,1],repeat=2))
    expected=sum(np.outer(K(p,q),x[q,p]) for q,p in product([0,1],repeat=2))
    a,b=rng.random(2)*6.2
    output=U.conj().T@phase(-b)@phase(b)@V@phase(-a)@phase(a)@U@before
    close(output,expected)
print("Four physical qubits. Vacuum restored, all four logical inputs exchanged.")
print("35 coherent reference tests. Every local gate preserves the excitation charge.")

def trace_norm_hermitian(M):
    return np.abs(np.linalg.eigvalsh(M)).sum()
def leakage(eta,Y):
    # Y gives the normalized received-mode / environmental tag amplitudes.
    modes,env=Y.shape
    direct=np.zeros((modes+2,env+1),complex)
    remote=np.zeros_like(direct)
    direct[0,0]=1
    remote[1:modes+1,:env]=math.sqrt(eta)*Y
    remote[-1,-1]=math.sqrt(1-eta)
    close(np.linalg.norm(remote),1)
    t0=direct.T@direct.conj()
    t1=remote.T@remote.conj()
    D=trace_norm_hermitian(t0-t1)/2
    C=math.sqrt(eta)*np.linalg.norm(Y[:,0])
    lo=1-C*C
    hi=(1-eta+math.sqrt(max(0.,(1+eta)**2-4*C*C)))/2
    assert lo-tol<=D<=hi+tol
    # The inaccessible system sees no phase on the equator. The receiver
    # uses the matched arrival mode and a balanced projection.
    if C>1e-8:
        w=np.r_[1,Y[:,0]/np.linalg.norm(Y[:,0]),0]/np.sqrt(2.)
    else:
        w=np.r_[1,np.zeros(modes+1)]
    for p in (0.,.61,math.pi,4.1):
        state=(direct+np.exp(1j*p)*remote)/math.sqrt(2.)
        close(state.T@state.conj(),(t0+t1)/2)
        R=state@state.conj().T
        if C>1e-8:
            projection=np.linalg.norm(w[1:-1].conj()@Y)**2
            close(np.vdot(w,R@w).real,(1+2*eta*projection+2*C*math.cos(p))/4)
        if p==0.: r0=R
        if p==math.pi:close(trace_norm_hermitian(R-r0)/2,C)
    return C,D,lo,hi

for i in range(200):
    leakage(float(rng.random()),rand(int(rng.integers(1,6)),int(rng.integers(2,6))))
print("200 random arrival maps. Receiver contrast and phase-blind environment passed.")
print("eta     tag overlap squared     contrast      D minimum     D maximum")
for eta,f in ((.25,.5),(.8,.75),(1.,.64),(1.,0.),(1.,1.)):
    y,z=math.sqrt(f),math.sqrt(1-f)
    C,D,lo,hi=leakage(eta,np.diag([y,z]))
    close(D,lo)
    _,D,_,_=leakage(eta,np.array([[y,z]]))
    close(D,hi)
    print(f"{eta:.2f}       {f:4.2f}                  {C:.7f}     {lo:.7f}     {hi:.7f}")

def cap(u,v):
    return (1+u+v)**2/8
def joint(v0,v1,t):
    # v0 is B-origin vector at B, v1 = (A-origin at B, A-origin at A).
    b,c=v1
    q=np.exp(1j*t)
    a=v0+q*(b+c)
    return np.linalg.norm(a[0]+q.conjugate()*a[1])**2/8

for _ in range(300):
    u=math.sqrt(float(rng.random()))
    v=math.sqrt(1-u*u)
    X=rand(2,5)
    Y=rand(2,5)
    Y-=np.vdot(X,Y)*X
    Y=u*Y/np.linalg.norm(Y)
    Z=v*rand(2,5)
    f4=np.mean([joint(X,(Y,Z),t*math.pi/2) for t in range(4)])
    f13=np.mean([joint(X,(Y,Z),t*2*math.pi/13) for t in range(13)])
    close(f4,f13)
    assert f4<=cap(u,v)+tol
print("300 random one-way outputs. Four-phase mean and joint upper bound passed.")
print("Transmitted power      contrast       joint fidelity (all phases)")
for j in range(101):
    e=F(j,100)
    u,v=math.sqrt(e),math.sqrt(1-e)
    O=read_here(True)@send(u)
    close(O.conj().T@Q@O,Q)
    close(O@K(0,0),K(0,0))
    close(O@K(1,0),u*K(0,1)+v*K(1,1))
    pr=[]
    for t in np.arange(16)*math.pi/8:
        z=np.exp(1j*t)
        actual=O@(K(0,0)+z*K(1,0))/math.sqrt(2)
        target=sum(K(q,p)*z**p for q,p in product([0,1],repeat=2))/2
        close(abs(np.vdot(target,actual))**2,cap(u,v))
        pr.append(np.linalg.norm(actual.reshape(8,2).sum(axis=1))**2/2)
    close(max(pr)-min(pr),u)
    if j in [0,25,50,90,99,100]:
        print(f"       {float(e):.2f}             {u:.7f}      {cap(u,v):.7f}")
    t=e/(1+e)
    # A lossy return is prepared with t units of transmitted power.
    value=(math.sqrt(1-t)+math.sqrt(e*t))**2/2
    close(value,float((1+e)/2))
    assert (1+e)*(1-t)==1
print("101 saturating one-way isometries and compensated return settings passed.")
print("Best worst-case joint fidelity %.10f"%((1+math.sqrt(2))**2/8))
