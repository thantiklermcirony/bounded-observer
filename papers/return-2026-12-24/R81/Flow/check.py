"""R81 Flow. Exact centrifugal clocks and finite-time radial errors."""
from fractions import Fraction as Q
from math import sqrt
from collections import defaultdict
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
import sympy as sp

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def close(a,b):
    np.testing.assert_allclose(a,b,rtol=2.e-11,atol=2.e-11)

def path(N,l):
    x=np.arange(N+1)
    f=(N-x)*(x+l+1)
    g=x*(N-x+l+1)
    off=-np.sqrt(f[:-1]*g[1:])
    return np.diag(f+g+l*(l+1))+np.diag(off,1)+np.diag(off,-1)

def check(N,l):
    # Exact nonsymmetric conjugate of the path.
    A=sp.zeros(N+1)
    values=[(j+l)*(j+l+1) for j in range(N+1)]
    for i in range(N+1):
        f=(N-i)*(i+l+1)
        g=i*(N-i+l+1)
        A[i,i]=l*(l+1)+f+g
        if i<N: A[i,i+1]=-f
        if i: A[i,i-1]=-g
    x=sp.Symbol('x')
    pol=sp.prod(x-a for a in values)
    assert A.charpoly(x).as_expr()==sp.expand(pol)
    # Projectors give the exact alternating phase sum.
    I=sp.eye(N+1)
    mirror=sp.zeros(N+1)
    for j,a in enumerate(values):
        P=I
        for b in values:
            if b!=a: P=P*(A-b*I)/(a-b)
        assert P*P==P
        mirror+=(-1)**j*P
    assert mirror==I[::-1,:]
    B=path(N,l)
    w,V=np.linalg.eigh(B)
    close(w,values)
    close(V[::-1],V*(-1)**np.arange(N+1))
    rho=np.sqrt(w+.25)
    close(rho,np.arange(N+1)+l+.5)
    # Inverse spectral reconstruction from eigenvalues only.
    weights=np.array([1/abs(np.prod(np.delete(w-e,j))) for j,e in enumerate(w)])
    weights/=weights.sum()
    close(weights,V[0]**2)
    rows=[np.sqrt(weights)]
    for i in range(N):
        y=rows[-1]*w
        for v in rows: y-=np.dot(y,v)*v
        rows.append(-y/np.linalg.norm(y))
    rows=np.stack(rows)
    close((rows*w)@rows.T,B)

def circuit(B):
    # Attach eight noncommuting three-state gates, then scatter the full operator.
    rng=np.random.default_rng(8102)
    Z=np.eye(3)
    P=np.eye(27,dtype=complex)
    for i in range(8):
        U=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
        Z=U@Z
        P[3*i+3:3*i+6,3*i+3:3*i+6]=Z
    W,T=np.linalg.eigh(P@np.kron(B,np.eye(3))@P.conj().T)
    S=(T*np.exp(-1j*np.pi*(np.sqrt(W+.25)+1)))@T.conj().T
    close(S[-3:,:3],1j*Z) # global phase exp(-i*pi*3.5)
    close(S[:-3,:3],0)

for N in range(1,11):
    for l in (1,2,5):
        check(N,l)
print("30 exact characteristic polynomials and mirror identities. Inverse reconstructions passed.")
B=path(8,2)
circuit(B)
print("All three input columns passed for eight noncommuting attached gates.")
print("Centrifugal barrier eigenvalues",*(j*(j+1) for j in range(2,11)))
j=np.arange(1,9)
h=np.sqrt(j*(9-j))
linear=58*np.eye(9)-6.5*(np.diag(h,1)+np.diag(h,-1))
w,V=np.linalg.eigh(linear)
close([w[0],w[-1]],[6,110])
amp=V[-1]@(V[0]*np.exp(-1j*np.pi*(1+np.sqrt(w+.25))))
print("Affine barrier same spectral endpoints. Ready probability %.10f"%abs(amp)**2)

# Exact Gaussian moments for L-B_mean_frequency. State coefficient at path n
# is measured in units of product of the first n off-diagonal entries.
def rate(i): return (8-i)*(i+3)*(i+1)*(10-i)
def diagonal(i): return 6+(8-i)*(i+3)+i*(11-i)
def act(y):
    out=defaultdict(Q)
    for (i,p),v in y.items():
        out[i,p-2]+=v*(diagonal(i)-p*(p-1))
        out[i,p]+=v*(2*p+1-Q(13,2))
        out[i,p+2]-=v
        if i<8: out[i+1,p-2]+=v
        if i>0: out[i-1,p-2]+=v*rate(i-1)
    return out

def moment(p):
    assert p%2==0 and p>=0
    a=Q(1)
    for j in range(12,p,2): a*=Q(j+1,2)
    for j in range(p,12,2): a/=Q(j+1,2)
    return a

def normsq(y,skip=False):
    u=Q()
    for (i,p),v in y.items():
        if skip and i==0: continue
        for (j,m),w in y.items():
            if i!=j: continue
            cost=v*w*moment(p+m)
            for k in range(i): cost*=rate(k)
            u+=cost
    return u

s={(0,6):Q(1)}
x=act(s)
variance=normsq(x)
lost=normsq(x,True)
fourth=normsq(act(x))
assert variance==Q(1069,66) and lost==Q(320,33)
assert variance/4096**2<Q(1,10**6)
print("Exact centered second moment",variance,"off-start part",lost,"centered fourth",fourth)
print("Uniform failure upper bound %.12g from T=4096 onward."%float(variance/4096**2))
def bounds(u):
    a=u*sqrt(lost)/2
    b=u*u*sqrt(fourth)/8
    return max(0,a-b)**2,(a+b)**2
for t in (4096,8192,float('inf')):
    lo,hi=bounds(1/4096+1/t)
    print("t/T = %.1f. Failure bracket %.12g to %.12g."%(t/4096,lo,hi))
    assert lo>0

# Independent spatial grid in the inverted coordinate. The exact bounds do not use it.
def grid(h,u):
    x=np.arange(h,9,h)
    f=x**6*np.exp(-x**2/2)
    f/=np.linalg.norm(f)
    w,V=np.linalg.eigh(B)
    z=[]
    for v in w:
        L=diags([-np.ones(len(x)-1)/h**2,2/h**2+v/x**2,-np.ones(len(x)-1)/h**2],[-1,0,1],format='csr')
        z.append(expm_multiply(1j*u/2*L,f))
    Y=(V*V[0])@np.stack(z)
    close(np.linalg.norm(Y),1)
    return np.linalg.norm(Y[1:])**2
for u in [2/4096,1/4096]:
    a=grid(0.04,u)
    b=grid(0.02,u)
    lo,hi=bounds(u)
    assert lo<a<hi and lo<b<hi and abs(a-b)<1.e-6*b
    print("Grid h=0.02. Failure %.12g, relative mesh change < 1e-6."%b)

# Apply the exact asymptotic scattering polynomial to the actual R80 bonds.
def actual():
    from pathlib import Path
    import sys
    from scipy.sparse import bmat,identity
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Baseline'))
    import machine as m
    mats=[[None]*9 for _ in range(9)]
    for i in range(9):
        mats[i][i]=B[i,i]*identity(3840)
    for i,U in enumerate(m.gates()):
        mats[i+1][i]=B[i+1,i]*U
        mats[i][i+1]=mats[i+1][i].getH()
    M=bmat(mats,format="csr")
    z=sp.Symbol('z')
    poly=sp.interpolate([(i*(i+1),(-1)**i) for i in range(2,11)],z)
    u=np.zeros(34560,complex)
    u[192*m.words.index((0,0,0,1,1,1))]=1
    v=np.zeros_like(u)
    for a in sp.Poly(poly,z).all_coeffs():
        v=M@v+float(a)*u
    close(v[:-3840],0)
    law=(abs(v[-3840:].reshape(20,4,4,6,2))**2).sum(axis=0)
    direct=np.empty_like(law)
    for (a,b),E in m.apparatus().items():
        sig=m.psi.T@E.T@m.psi.conj()
        for c,L in enumerate([L for i in (0,2) for L in m.tags(i)]):
            for j,f in enumerate([1,-1]):
                direct[m.keys.index(a),m.keys.index(b),c,j]=m.tr(sig@(np.eye(8)+f*L))/12
    close(law,direct)
    close(law.sum(),1)
    print("34560-dimensional angular and data barrier. All 192 asymptotic R80 probabilities matched.")
actual()
assert Q(13,2)+Q(2,11)*(6-30)==Q(47,22)
assert Q(13,2)+Q(2,11)*(110-30)==Q(463,22)
print("Conditional mean square radii at the reference event: 47/22 and 463/22.")
