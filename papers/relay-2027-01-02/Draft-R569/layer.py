"""Transfer time of one site. NumPy only. Quadrature at fixed grid sizes."""
import os
for name in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[name]='1'
from itertools import product
from math import pi,log,sqrt
import numpy as np
if not __debug__:raise RuntimeError('Enable assertions')
b=.75
h=5+b
u=h*h-25
mu=-log(b)
I=np.eye
dag=lambda a:a.conj().swapaxes(-1,-2)
trace=lambda a:np.trace(a,axis1=-2,axis2=-1)
rng=np.random.default_rng(56925)
def close(x,y,tol=1.e-9):
    assert np.max(np.abs(x-y))<tol, np.max(np.abs(x-y))
r=np.zeros((5,4))
for i in range(1,5):
    r[:i,i-1]=1
    r[i,i-1]=-i
    r[:,i-1]*=sqrt(5/(4*i*(i+1)))
s=np.array([I(2),[[0,1j],[1j,0]],[[0,1],[-1,0]],np.diag([1j,-1j])])
G=np.einsum('ji,iab->jab',r,s)
H=np.diag([1.,1.,0.,0.,1.,1.,0.,0.])
def assemble(z):
    # z is (...,5), one entry per door in a sector.
    p=z.sum(axis=-1)
    X=p[...,None,None]*I(2)
    M=np.einsum('...i,ijk->...jk',z,G)
    N=np.einsum('...i,ijk->...jk',z,dag(G))
    zero=np.zeros_like(X)
    def blocks(a,c):return np.concatenate([np.concatenate([zero,a],axis=-1),np.concatenate([c,zero],axis=-1)],axis=-2)
    site=blocks(X,dag(X))
    B=h*I(4)-site
    C=blocks(M,-dag(N))
    E=np.concatenate([np.broadcast_to(I(4),C.shape),-C],axis=-1)
    T=dag(E)@np.linalg.solve(B,E)
    T[...,4:,4:]+=B
    lam,V=np.linalg.eigh(T)
    ell=np.log(lam)
    assert np.max(ell[...,3])<=-mu+1e-9 and np.min(ell[...,4])>=mu-1e-9
    w=ell[...,4:,None]-ell[...,None,:4]
    weights=abs(dag(V[...,4:])@H@V[...,:4])**2
    return T,ell,V,w,weights

def invariants(z):
    from itertools import combinations
    pairs=list(combinations(range(5),2))
    c=lambda e:abs(z[e[0]]-z[e[1]])**2
    K=25-abs(z.sum())**2
    J=.5*sum(c(e)*c(f) for e,f in combinations(pairs,2) if not set(e)&set(f))
    return np.array([K,J])
def jac(t):
    return invariants(np.exp(1j*np.array([pi+t[0],pi/2+t[1],0.,0.,0.])))
eps=1e-5
J=np.column_stack([(jac(e)-jac(-e))/(2*eps) for e in I(2)*eps])
close(J,[[2,4],[0,24]],3e-8)
for theta in [np.zeros(5),np.arange(5)*2*pi/5,*rng.uniform(-pi,pi,(64,5))]:
    z=np.exp(1j*theta)
    T,ell,O,w,W=assemble(z)
    K,J=invariants(z)
    roots=np.cosh(ell[[4,6]])
    close(sum(roots),h+h*(4+K)/(4*(u+K)))
    close(np.prod(roots),((1+b*b)*(1+(b+10)**2)+(2.5*h*h-39)*K+25*J/4)/(4*(u+K)))
    P=O[:,4:]@dag(O[:,4:])
    close(W.sum(),trace(P@H@(I(8)-P)@H))
    if K<1.e-10:
        close(W.sum(),1.)
        close((W*w).sum(),mu+log(10+b))
    if abs(K-25)<1.e-10:
        assert np.max(np.linalg.eigvalsh(P[:2,:2]))<=1/h+1.e-9
    for t in (-.87,.08,2.2):
        U=(O*np.exp(1j*t*ell))@dag(O)
        Ht=dag(U)@H@U
        cov=trace(P@Ht@(I(8)-P)@H)
        close(cov,np.sum(W*np.exp(-1j*t*w)))
print('Rank-two Jacobian, 66 transfer symbols and 198 ordered covariances checked.')
print('side  total mass   mean frequency    G(0.1)/G(0)             G(1)/G(0)')
for m in (4,6,8,10,12,16):
    arrays=np.zeros(4,complex)
    axis=np.exp(2j*pi*np.arange(m)/m)
    z=np.ones((m**3,5),complex)
    z[:,1:4]=np.array(list(product(axis,repeat=3)))
    for a in axis:
        z[:,0]=a
        _,_,_,w,W=assemble(z)
        arrays+=np.array([W.sum(),np.sum(W*w),*(np.sum(W*np.exp(-1j*t*w)) for t in (.1,1.))])
    arrays/=m**4
    gamma=arrays[0].real
    vals=arrays/gamma
    assert mu*2<vals[1].real and 0<gamma<1 and vals[2].imag<0
    print(f'{m:4}  {gamma:.8f}     {vals[1].real:.8f}     {vals[2]:.7f}     {vals[3]:.7f}')
print('The grid estimates are quadrature, not a simulation of the full ensemble or time recurrence.')
