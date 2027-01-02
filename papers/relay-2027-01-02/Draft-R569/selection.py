"""Finite checks for Selection.md. Synthetic inputs, no equilibrium draws."""
import numpy as np
from math import sqrt,pi
if not __debug__:raise RuntimeError("Enable assertions")
rng=np.random.default_rng(56948)
adj=lambda X:X.conj().T
norm=lambda X:np.linalg.norm(X)
def close(X,Y):
    assert norm(X-Y)<2.e-8
def bound(a,b):
    assert a<=b+2.e-8
def herm(n):
    X=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n))
    X=X+adj(X)
    return X*sqrt(n)/norm(X)
def windows(A,h):
    s,U=np.linalg.eigh(A)
    N=int(max(abs(s))/h)+2
    ans=[]
    for a in np.arange(-N,N+1)*h:
        v=np.cos(pi*.5*np.minimum(abs(s-a)/h,1.))
        if v.max()>1.e-10:ans.append((a,(U*v)@adj(U)))
    close(sum(P@P for a,P in ans),np.eye(len(A)))
    return ans
def frame(d,h):
    A,B=herm(d),herm(d)
    T=1j*(A@B-B@A)/h**2
    t,S=np.linalg.eigh(T)
    delta=max(t)/6
    F=(S*np.clip(t/delta-1,0,1))@adj(S)
    bound(norm(A@F-F@A),norm(A@T-T@A)/delta)
    P=windows(A,h);Q=windows(B,h)
    bound(sum(norm(B@G-G@B)**2 for _,G in P),pi**2*norm(A@B-B@A)**2/(4*h**2))
    V=[];ax=[];bx=[]
    for a,G in P:
        for b,H in Q:
            V.append(F@G@H)
            ax.extend([a]*d);bx.extend([b]*d)
    V=np.column_stack(V)
    close(V@adj(V),F@F)
    bound(norm(A@V-V*ax),norm(A@F-F@A)+sqrt(d)*h)
    bound(norm(B@V-V*bx),norm(B@F-F@B)+sqrt(d)*h+pi*norm(A@B-B@A)/(2*h))
    # At these toy sizes the conservative guaranteed count is one.
    # Select more columns greedily while directly checking their singular values.
    chosen=[]
    for j in np.argsort(-np.linalg.norm(V,axis=0)):
        if norm(V[:,j])<1.e-9:break
        ix=chosen+[j]
        U=V[:,ix]/np.linalg.norm(V[:,ix],axis=0)
        if np.linalg.svd(U,compute_uv=False)[-1]>sqrt(15/32):chosen=ix
        if len(chosen)>=d//4:break
    V=V[:,chosen]/np.linalg.norm(V[:,chosen],axis=0)
    L,s,R=np.linalg.svd(V,full_matrices=False)
    U=L@R
    close(adj(U)@U,np.eye(len(chosen)))
    assert np.linalg.eigvalsh(adj(U)@T@U)[0]>=delta-1.e-10
    for Z,x in ((A,np.array(ax)[chosen]),(B,np.array(bx)[chosen])):
        bound(norm(Z@U-U*x),norm(Z@V-V*x)/min(s))
    print('frame',d,'width',h,'columns',len(chosen),'minimum singular value',f'{min(s):.6f}')
for d in (8,12,20):
    for h in (.45,.9):frame(d,h)
# Weighted frame of two orthonormal bases, each column has weight one half.
d=768
C=np.column_stack([np.eye(d),np.fft.fft(np.eye(d),axis=0,norm='ortho')])
G=np.zeros((d,d),complex)
I=np.eye(d)
close(.5*C@adj(C),I)
W=d;m=d//256
b=.5
pot=-2*d
for k in range(m):
    t=b-8/W
    R=np.linalg.inv(G-t*I)
    old=np.trace(R).real
    change=pot-old
    bound((8/W)*(t/b)*norm(R)**2,change)
    vals=np.einsum('ij,ij->j',C.conj(),R@C).real+np.linalg.norm(R@C,axis=0)**2/change
    assert vals.mean()<-1
    candidates=np.flatnonzero(vals<-1)
    assert len(candidates)>0
    j=int(candidates[len(candidates)*((k+1)%3+1)//4])
    u=C[:,j]
    G+=np.outer(u,u.conj())
    eig=np.linalg.eigvalsh(G)
    assert sum(eig>t)==k+1
    new=np.sum(1/(eig-t))
    bound(new,pot)
    print('barrier',k+1,'minimum positive eigenvalue',f'{eig[-k-1]:.6f}','potential',f'{new:.6f}')
    b=t;pot=new
print('All finite frame, polar and selection checks passed.')
