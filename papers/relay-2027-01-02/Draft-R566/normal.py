"""Independent finite checks of the nearest-foot Jacobian and far entries.
The normal chart is differentiated directly. The minimizing Hessian is
independently differenced against the squared angular distance.
"""
from itertools import combinations
from math import sqrt, log, pi
from fractions import Fraction as F
import numpy as np

if not __debug__:raise RuntimeError("Enable assertions")
norm=np.linalg.norm
rng=np.random.default_rng(56624)

def dag(A):return A.conj().swapaxes(-1,-2)
def unit(H):
    w,Q=np.linalg.eigh(H)
    return (Q*np.exp(1j*w)[...,None,:])@dag(Q)

def tangent_basis(n):
    Z=[]
    for i,j in combinations(range(n),2):
        for c in (1.,1j):
            E=np.zeros((n,n),complex)
            E[i,j]=c/sqrt(2)
            E[j,i]=E[i,j].conjugate()
            Z.append(E)
    return np.array(Z)

def measure(n,scale):
    pairs=list(combinations(range(n),2))
    base=tangent_basis(n)
    x=rng.uniform(-pi,pi,size=(4,n))
    v=np.array([1-np.exp(1j*(x[:,i]-x[:,j])) for i,j in pairs])
    r=norm(v,axis=1)
    assert min(r)>.5
    basis=np.linalg.qr(v[...,None],mode="complete")[0][:,:,1:]
    y0=rng.normal(size=(len(pairs),3,2))*scale
    a=4*n+len(base)
    count=a+y0.size
    assert count==4*n*n
    eye=np.eye(count)

    def foot(z,only=False):
        phases=x+z[:4*n].reshape(x.shape)
        P=unit(np.einsum('a,aij->ij',z[4*n:a],base))
        D=np.array([np.diag(np.exp(1j*t)) for t in phases])
        if only:return P@D@dag(P)
        w=y0+z[a:].reshape(y0.shape)
        y=np.einsum('hij,hj->hi',basis,w[:,:,0]+1j*w[:,:,1])/sqrt(2)
        Y=np.zeros_like(D)
        for k,(i,j) in enumerate(pairs):
            d=1-np.exp(1j*(phases[:,i]-phases[:,j]))
            yy=y[k]-d*np.vdot(d,y[k])/np.vdot(d,d)
            Y[:,i,j]=yy
            Y[:,j,i]=yy.conj()
        return P@(unit(Y)@D)@dag(P), Y

    V,Y=foot(np.zeros(count))
    h=2e-6
    cols=np.array([((foot(z*h)[0]-foot(-z*h)[0])/(2*h)).ravel() for z in eye])
    gram=(cols.conj()@cols.T).real
    actual=np.linalg.slogdet(gram)[1]/2
    def cost(z):
        w=np.linalg.eigvals(V@dag(foot(z,True)))
        return np.sum(np.angle(w)**2)/2
    H=np.zeros((a,a))
    h=1.e-4
    for i in range(a):
        p=h*eye[i]
        assert abs(cost(p)-cost(-p))/(2*h)<1e-6
        for j in range(i+1):
            q=h*eye[j]
            H[i,j]=H[j,i]=(cost(p+q)+cost(-p-q)-cost(p-q)-cost(-p+q))/(4*h*h)
    assert np.linalg.eigvalsh(H).min()>0
    jlog=0
    for w in np.linalg.eigvalsh(Y):
        for l,m in combinations(w,2):
            jlog+=2*log(np.sinc((l-m)/(2*pi)))
    predicted=jlog+np.linalg.slogdet(H)[1]-2*np.log(r).sum()
    assert abs(actual-predicted)<1.e-5, (actual,predicted)
    return V,Y,x

def far_entries(n,scale):
    # Generate a near collision and a separated sector.
    x=rng.uniform(-pi,pi,size=(4,n))
    x[:,1]=x[:,0]+scale*rng.normal(size=4)
    if n>4:x[:,3]=x[:,2]+scale*rng.normal(size=4)
    v=1-np.exp(1j*(x[:,:,None]-x[:,None,:]))
    r=norm(v,axis=0)
    Y=np.zeros_like(v)
    tau=.1
    for i,j in combinations(range(n),2):
        a=v[:,i,j]
        c=rng.normal(size=4)+1j*rng.normal(size=4)
        y=c-a*np.vdot(a,c)/np.vdot(a,a)
        Y[:,i,j]=y*(scale if r[i,j]<tau else scale**2)
        Y[:,j,i]=Y[:,i,j].conj()
    D=np.array([np.diag(np.exp(1j*t)) for t in x])
    V=unit(Y)@D
    true=[]
    linear=[]
    for i,j in combinations(range(4),2):
        true.append((V[i]@V[j]-V[j]@V[i])@dag(D[i]@D[j]))
        linear.append(1j*(v[j]*Y[i]-v[i]*Y[j]))
    true=np.array(true)
    linear=np.array(linear)
    assert abs(norm(linear)-norm(Y*r[None,:,:]))<1e-11
    eps=norm(Y)
    far=(r>tau)
    frac=norm((true-linear)[:,far])
    assert frac<=50*(eps*norm(Y[:,r>tau/2])+eps**3)+1.e-13

for q in (2,3,4):
    for scale in (.001,.03):
        measure(q,scale)
print("Six full Jacobians through four colors matched the independent Hessian formula.")
for q in (3,5,8,12):
    for scale in (1.e-2,1.e-3,1.e-4,1.e-5):
        for _ in range(8):
            far_entries(q,scale)
print("128 far-remainder and pair-normal identities passed.")
alpha=F(3,16)
P=96
assert P>72 and P*(F(1,4)-alpha)>5 and P*(8*alpha-1)>24
print("Power margins for P=96, alpha=3/16:",P//4-18,P*(F(1,4)-alpha)-5,P*(8*alpha-1)-24)
for n in (3,9,17,31,100):
    grid=np.exp(2j*pi*np.arange(n)/n)
    logv=sum(2*log(abs(grid[i]-grid[j])) for i,j in combinations(range(n),2))
    assert abs(logv-n*log(n))<1.e-8
print("Five grid Vandermonde comparisons passed. No equilibrium simulation.")
