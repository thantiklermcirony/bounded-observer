"""Finite checks of ingredients in Window.md. No equilibrium sampling.
Python, NumPy, SciPy and the supplied R560 reference.
"""
from pathlib import Path
import sys
from itertools import combinations
from math import log, pi, sqrt
from fractions import Fraction
import numpy as np

if not __debug__:
    raise RuntimeError("Keep Python assertions enabled")
here=Path(__file__).resolve().parent
ref=here.parent/'Draft-R560'/'reference'
if not ref.exists():
    ref=here.parents[1]/'outputs'/'Draft-R560'/'reference'
sys.path.insert(0,str(ref))
import stack_holds_it as F
F.doors(5)
F.S.KIND.update(G=F.S.tables(5),pairs=True)
rng=np.random.default_rng(56619)
norm=np.linalg.norm

def dag(x):
    return x.conj().swapaxes(-1,-2)

def herm(n):
    v=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return (v+dag(v))/(2*n)

def unit(H):
    w,Q=np.linalg.eigh(H)
    return (Q*np.exp(1j*w))@dag(Q)

def diagpart(a):
    return np.diag(np.diag(a))

def off(a):
    return a-diagpart(a)

def cluster(H,delta):
    n=len(H[0])
    V=np.eye(n,dtype=complex)
    clusters=[list(range(n))]
    for k in range(4):
        new=[]
        for c in clusters:
            Q=V[:,c]
            x,U=np.linalg.eigh(dag(Q)@H[k]@Q)
            Q=Q@U
            V[:,c]=Q
            cut=[0]+list(1+np.flatnonzero(np.diff(x)>4*sqrt(delta)))+[len(c)]
            for a,b in zip(cut,cut[1:]):
                new.append(c[a:b])
            for i in range(k+1,4):
                R=dag(Q)@H[i]@Q
                mask=np.abs(x[:,None]-x[None,:])>4*sqrt(delta)
                assert norm(R[mask])<=.501*sqrt(delta)
        clusters=new
    assert norm(V@dag(V)-np.eye(n))<1e-10
    return dag(V)@H@V

def check_volume(n,tau):
    x=rng.uniform(-1.,1.,size=(4,n))
    x[:,1]=x[:,0]+tau*rng.normal(size=4)
    H=np.array([np.diag(a)+tau*herm(n) for a in x])
    delta=max(norm(H[i]@H[j]-H[j]@H[i]) for i,j in combinations(range(4),2))
    A=cluster(H,delta)
    eps=max(sqrt(delta),max(norm(off(h)) for h in A))
    assert eps<=20*n**1.5*sqrt(delta)
    D=A.diagonal(axis1=-2,axis2=-1).real
    K=np.zeros((n,n),complex)
    for i,j in combinations(range(n),2):
        v=D[:,i]-D[:,j]
        z=A[:,i,j]
        r=norm(v)
        T=z-v*(v@z)/(r*r) if r else z
        assert abs(r*r*norm(T)**2-norm(np.outer(v,z)-np.outer(z,v))**2/2)<1e-11
        assert norm(T)*(r+eps)<12*eps**2
        K[i,j]=np.exp(2j*pi*rng.random())*eps/(n*(r+eps))
        K[j,i]=np.conj(K[i,j])
    U=unit(K)
    M=U@A@dag(U)
    assert max(norm(off(h)) for h in M)<=2.00001*eps
    assert np.max(abs(M.diagonal(axis1=-2,axis2=-1)-D))<=2.00001*eps

def sector(x,b,L):
    z=np.exp(1j*np.r_[x,0])
    U=np.array([np.diag([a,1]) for a in z])
    B,C=F.parts(U)[2:4]
    B=B[1::4,1::4]
    C=C[1::4,1::4]
    H=np.kron(np.eye(L),B)-np.kron(np.eye(L,k=-1),np.eye(4))
    M=np.kron(np.eye(L),C)
    W=np.block([[H,M],[-dag(M),dag(H)]])
    f=np.linalg.slogdet(W)[1]
    Ts=F.up(B,C)[2]
    g=np.linalg.slogdet(B)[1]+np.maximum(0,np.log(np.linalg.eigvalsh(Ts))).sum()
    vals=np.linalg.svd(W,compute_uv=False)
    d=norm(x)
    if d==0:
        assert abs(f-4*L*log(b*(b+10)))<1e-8
        assert abs(g-4*log(b+10))<1e-8
    assert vals[-1]>0.005*max(b**L,min(1,d))
    assert f-L*g-4*log(d+b**L)<10.
    return f

def check_source(b):
    F.REST=1.-b
    T=rng.uniform(-2.,2.,size=(3,4))
    U=np.array([np.diag(u) for u in np.exp(1j*np.column_stack((T,np.zeros(3))).T)])
    for L in (1,3,6):
        direct=np.linalg.slogdet(F.row(U,L))[1]
        paired=sum(sector(x-y,b,L) for x in T for y in T)
        assert abs(direct-paired)<1e-8
    for L in (1,3,6,10):
        for r in (0.,b**(2*L),b**L,b**(L/2),.1,1.0):
            sector(np.array([r,0,0,0]),b,L)
    print('b',b,'three full determinant factorizations and 24 proximity probes passed')

for n in (3,5,8,12):
    for tau in (1e-3,1e-5,1e-7,1e-9):
        for _ in range(8):
            check_volume(n,tau)
print('128 cluster, transverse-volume and conjugation checks passed.')
for b,h,rho in ((Fraction(1,2),2048,Fraction(19,20)),(Fraction(3,4),8192,Fraction(99,100))):
    assert 2000*rho**(h//8)<1
    for B in range(8,513):
        for L in {B//8,B//6,(B-1)//4}:
            assert b**(8*L)<=b**(B-8)
    check_source(float(b))
print('Both Fourier-window exponents and the layer-rounding inequalities passed.')
print('Finite checks of bounds and normalizations only. No sampling of equilibrium.')
