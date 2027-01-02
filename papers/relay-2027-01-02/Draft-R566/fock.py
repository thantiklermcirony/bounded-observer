"""Positive transfer, open/ring determinants, Bell moments and spectra.
Run with python -B. Requires NumPy, SciPy and the archived R560 source.
"""
import os,sys
for v in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[v]='1'
from pathlib import Path
from itertools import combinations,product
from fractions import Fraction as Fr
from math import log,pi
import numpy as np

if not __debug__:raise RuntimeError("Enable assertions")
folder=Path(__file__).resolve().parent
dest=folder.parent/'Draft-R560'/'reference'
if not dest.exists():dest=folder.parent.parent/'outputs/Draft-R560/reference'
sys.path.insert(0,str(dest))
import stack_holds_it as src
assert Path(src.__file__).resolve()==(dest/'stack_holds_it.py').resolve()
src.doors(5)
src.S.KIND.update(G=src.S.tables(5),pairs=True)

def mat(U):
    _,Q,B,C,*_=src.parts(U)
    return Q,B,C,src.up(B,C)[2]

def unit(q):
    return np.linalg.qr(rng.standard_normal((q,q))+1j*rng.standard_normal((q,q)))[0]

def adj(A):
    return A.conj().T

def close(x,y,atol=1e-9):
    assert np.allclose(x,y,rtol=1e-10,atol=atol),np.max(np.abs(x-y))

def ld(A):
    return np.linalg.slogdet(A)[1]

def levels(K,H):
    f,g=1+b*b,1+(10+b)**2
    a=4*(u+K)
    U=2*(b*g+(10+b)*f)+5*h*K
    v=f*g+(2.5*h*h-39)*K+6.25*H
    D=U*U-4*a*v
    assert np.min(D)>-1e-6
    w=np.sqrt(np.maximum(0,D))
    return np.arccosh((U-w)/(2*a)),np.arccosh((U+w)/(2*a))

def sector(z):
    U=np.array([np.diag([v,1]) for v in z])
    _,B,_,T=mat(U)
    return B[1::4,1::4],T[1::4,1::4]

def KH(z):
    K=25-abs(sum(z))**2
    H=.5*sum(abs(z[i]-z[j])**2*abs(z[k]-z[l])**2
             for i,j in combinations(range(5),2) for k,l in combinations(range(5),2)
             if (i,j)<(k,l) and not {i,j}&{k,l})
    return K,H

def random_checks(q):
    U=np.array([unit(q) for _ in range(5)])
    Q,B,C,T=mat(U)
    N=q*q
    n=len(B)
    X=sum(Q)/5
    W=X@adj(X)
    rho=25/h**2
    Z=np.linalg.inv(np.eye(N)-rho*W)
    close(T[:2*N,:2*N],np.kron(np.eye(2),Z/h))
    tr=np.trace(T)/N
    close(tr,5*h+(4-u)*np.trace(Z)/(h*N))
    lam=np.linalg.eigvalsh(W)
    close(tr,5*h+(4-u)/h*sum(rho**t*np.mean(lam**t) for t in range(160)))
    for t in (1,2):
        route=0.
        for word in product(range(5),repeat=2*t):
            V=np.eye(q)
            for j in range(0,2*t,2):
                V=U[word[j]]@adj(U[word[j+1]])@V
            route+=abs(np.trace(V)/q)**2
        close(route/25**t,np.mean(lam**t))
    E,V=np.linalg.eigh(T)
    assert np.min(E)>0
    close(ld(T),0)
    Ureal=(V*np.exp(1j*.4*np.log(E)))@adj(V)
    close(Ureal@adj(Ureal),np.eye(2*n))
    for z in (.17,.71,1.,1.82):
        D=np.block([[B+np.eye(n)*z,C],[-adj(C),B+np.eye(n)/z]])
        close(ld(D)+n*log(z),ld(B)+ld(np.eye(2*n)+z*T))
    for L in (1,2,3):
        wo=L*ld(B)+ld(np.linalg.matrix_power(T,L)[n:,n:])
        wr=L*ld(B)+np.log1p(E**L).sum()
        close(wo,ld(src.row(U,L)))
        close(wr,ld(src.row(U,L,-1)))
        close(wo,src.count(U,L,'whole'))
        close(wr,src.count(U,L,'ring'))
    print(f"q={q} source determinants, matrix compression, trace, fugacity and 650 routes passed.")

def spectra():
    for z in (np.ones(5),np.array([-1,1,1,1,1]),np.array([1j,-1j,1,1,1]),
              *np.exp(1j*rng.uniform(-pi,pi,(64,5)))):
        K,H=KH(z)
        B,T=sector(z)
        E=np.linalg.eigvalsh(T)
        lo,hi=levels(K,H)
        assert lo>=-log(b)-1e-10
        close(np.log(E),np.repeat([-hi,-lo,lo,hi],2))
        R=4*(np.trace(T)/4-h)/h
        close((u*R-4)/(1-R),K)
        for L in (1,2,3):
            ring=lambda l:l*ld(B)+ld(np.eye(8)+np.linalg.matrix_power(T,l))
            contrast=(2*ring(L)-ring(2*L))/(8*b**L)
            heat=np.exp(-L*(np.abs(np.log(E))+log(b))).sum()/4
            assert abs(contrast/heat-1)<1.5*b**L+1e-5
    print("67 sectors: spectrum, metric inversion and ring contrast bounds passed.")
    B,T=sector(np.ones(5))
    for L in (1,2,4):
        close(ld(B)+ld(np.linalg.matrix_power(T,L)[4:,4:])/L,4*log(u))
        close(ld(B)+np.maximum(0,np.log(np.linalg.eigvalsh(T))).sum(),4*log(10+b))
    print("At coincidence the open boundary loses 4 log(1/b) per ordered pair.")
    for z in (np.array([-1,1,1,1,1]),np.array([1j,-1j,1,1,1])):
        K,H=KH(z)
        lo,hi=levels(K,H)
        print(f"K={K:.0f} H={H:.0f} lower gap {lo:.6f} upper gap {hi:.6f}")
    for y in (.02,.01,.005,.002):
        z=np.exp(1j*np.array([y,0,0,0,0]))
        K,H=KH(z)
        _,T=sector(z)
        slope=(np.log(np.linalg.eigvalsh(T)[4])+log(b))*25/K
        assert abs(slope-float(kappa))<200*y*y

def exterior():
    # Check the full 256-dimensional Fock character of a nontrivial pair.
    B,T=sector(np.exp(1j*np.array([.34,.76,.48,-.17,0.])))
    traces=np.zeros(4)
    for k in range(9):
        choices=list(combinations(range(8),k))
        G=np.array([[np.linalg.det(T[np.ix_(a,c)]) for c in choices] for a in choices])
        close(G,adj(G))
        assert np.linalg.eigvalsh(G)[0]>0
        for L in range(4):
            M=np.linalg.matrix_power(G,L)
            traces[L]+=np.trace(M).real
            if k==4:close(M[-1,-1],np.linalg.det(np.linalg.matrix_power(T,L)[4:,4:]))
    for L in range(4):close(traces[L],np.linalg.det(np.eye(8)+np.linalg.matrix_power(T,L)))
    print("Explicit 256-state Fock space: all nine particle sectors, open and ring tests passed.")

def grid(m):
    # Uniform grid. Phase differences have the same histogram.
    # Fold the first four coordinates by permutations for faster checks.
    from itertools import combinations_with_replacement
    pts=np.array(list(combinations_with_replacement(range(m),4)),dtype=np.int16)
    w=np.ones(len(pts))
    for j in range(1,4):
        w*= (j+1)/(1+(pts[:,:j]==pts[:,j,None]).sum(axis=1))
    close(w.sum(),m**4)
    w/=m**4
    phases=np.exp(2j*pi*pts/m)
    p=1+phases.sum(axis=1)
    e=(p*p-1-(phases**2).sum(axis=1))/2
    K=25-abs(p)**2
    H=20-6*(20-K)+abs(e)**2
    lo,hi=levels(K,H)
    limit=5**2.5/(16*pi*pi*float(kappa)**2)
    print(f"Uniform grid, not assumed optimal. Predicted asymptotic coefficient {limit:.8f}")
    print("L    L² heat    L² contrast   L² Bell")
    for L in (4,8,16,32,64,128):
        heat=0.
        contrast=0.
        for energy in (lo,hi):
            x=np.exp(-L*energy)
            heat+=(w@x)/b**L
            # Cancel the linear ring terms analytically.
            contrast+=w@(2*np.log1p(x)-np.log1p(x*x))/(2*b**L)
        bell=w@((1-K/25)**int(kappa*L))
        assert abs(contrast/heat-1)<=1.5*b**L+1e-10
        print(f"{L:3}",*[f"{r*L*L:.8f}" for r in (heat,contrast,bell)])
    # Keep the slow pre-asymptotic behavior visible at the finite grid endpoint.

def hermite():
    # Finite local quadrature around coincidence. This checks the Laplace
    # coefficient independently, without claiming an interval enclosure.
    c=(f+1/f)/2
    s=(1/f-f)/2
    D=20*(f*(10+f)-1)
    r=kappa/25
    a=r*s
    beta=(4*f*(10+f)*a*a+(-5*(5+f)+8*c)*a)/(D*s)-c*a*a/(2*s**3)
    gamma=Fr(25,4)/(D*s)
    correction=1/(10*r)-6*(beta+gamma/20)/r**2
    assert correction=={Fr(1,2):Fr(8329,680),Fr(3,4):Fr(25703589,2092195)}[f]
    P=np.eye(5)[:,:4]-1/5
    basis=np.linalg.qr(P)[0]
    x,w=np.polynomial.hermite.hermgauss(16)
    X=np.array(np.meshgrid(x,x,x,x,indexing='ij')).reshape(4,-1)
    W=np.prod(np.array(np.meshgrid(w,w,w,w,indexing='ij')).reshape(4,-1),axis=0)/pi**2
    print("Haar relative correction",str(correction),"=",f"{float(correction):.6f}")
    print("Local quadrature: L and L times relative error against leading term")
    for L in [512,1024,2048,4096]:
        z=np.exp(1j*basis@X/np.sqrt(float(5*r)*L))
        p=z.sum(axis=0)
        e=(p*p-(z*z).sum(axis=0))/2
        K=25-abs(p)**2
        H=20-6*(20-K)+abs(e)**2
        lo,hi=levels(K,H)
        estimate=L*(W@np.exp((X*X).sum(axis=0)-L*(lo+log(b)))-1)
        print(f"{L}  {estimate:.6f}")
    assert abs(estimate-float(correction))<.1


for f,kappa in [(Fr(1,2),Fr(10,3)),(Fr(3,4),Fr(230,21))]:
    c=(f+1/f)/2
    A=5*(5+f)**2/2-39-5*(5+f)*c+4*c*c
    assert 25*A/(10*(f*(10+f)-1)*(1/f-f))==kappa
    b=float(f)
    h=5+b
    u=b*(10+b)
    src.REST=1-b
    rng=np.random.default_rng(566)
    print(f"b={f}  kappa={kappa}")
    for q in (2,3,4,5):random_checks(q)
    spectra()
    exterior()
    grid(64)
    hermite()
