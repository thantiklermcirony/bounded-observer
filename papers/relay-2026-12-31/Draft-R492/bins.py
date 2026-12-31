"""A direct weighted-Gram simulation with imperfect conservation. Synthetic data."""
import numpy as np
from math import pi,sqrt

rng=np.random.default_rng(492)
op=lambda x:np.linalg.norm(x,2)
nuclear=lambda x:np.linalg.svd(x,compute_uv=False).sum()
dag=lambda x:x.conj().T

def rand(n,k):
    return rng.normal(size=(n,k))+1j*rng.normal(size=(n,k))

def lowrank(n):
    z=rand(n,n)
    return z+dag(z)

def rot(h,theta):
    a,u=np.linalg.eigh(h)
    return (u*np.exp(1j*a*theta))@dag(u)

def root(h):
    a,u=np.linalg.eigh(h)
    return (u*np.sqrt(a.clip(0)))@dag(u)

def angle(x):
    return np.angle(np.exp(1j*x))

def filters(E,t):
    nodes=t*E
    r=len(E)
    q=8*r+1
    theta=2*pi*np.arange(q)/q
    factors=1-np.cos(theta[None,:]-nodes[:,None])
    S=factors.prod(axis=0)
    coeff=lambda x:np.fft.fft(x)/q
    freq=np.fft.fftfreq(q,1/q)
    N=lambda x:2/sqrt(3)*abs(coeff(x)).sum()
    sep=min(abs(angle(a-b)) for a in nodes for b in nodes if a!=b)
    C=[]
    xx=2*pi*(np.arange(1001)+.37)/1001
    diff=angle(xx[None,:]-nodes[:,None])
    chi=np.argmin(abs(diff),axis=0)
    sc=(1-np.cos(diff)).prod(axis=0)
    for i,v in enumerate(nodes):
        y=v-np.delete(nodes,i)
        den=1-np.cos(y)
        grad=(np.sin(y)/den).sum()
        L=np.delete(factors,i,axis=0).prod(axis=0)/den.prod()
        P=L*(1-grad*np.sin(theta-v))
        D=pi**2*(freq**2*abs(coeff(P))).sum()/(4*(1-np.cos(sep/2))**(r-1))
        assert abs(coeff(P)[abs(freq)>r+.01]).sum()<1e-8
        fo=(1-np.cos(np.delete(diff,i,axis=0))).prod(axis=0)/den.prod()
        residual=abs((chi==i)-fo*(1-grad*np.sin(xx-v)))
        assert np.all(residual<=D*sc+1e-8)
        C.append(N(P)+D*N(S))
    return np.array(C)

def trial(r,m,strength,mismatch,t,C):
    E=np.arange(r)
    K=np.repeat(E,2)
    G=np.arange(m)/(m-1)
    total=np.add.outer(K,G).ravel()
    L=len(total)
    # V acts on the signal and reference, with the pointer starting blank.
    take=np.arange(L).reshape(r,2,m)[:,0,:].ravel()
    H0=total[take]
    h=lowrank(L)
    h[abs(total[:,None]-total)>1e-10]=0
    V=(rot(lowrank(L),mismatch)@rot(h,strength))[:,take]
    assert op(dag(V)@V-np.eye(r*m))<2e-12
    defect=op(total[:,None]*V-V*H0)
    U=rand(r,7)
    U/=np.linalg.norm(U)
    eta=rand(m,1).ravel()
    eta/=np.linalg.norm(eta)
    O=V@np.kron(U,eta[:,None])
    X=np.einsum('abj,b->aj',O.reshape(2*r,m,-1),eta.conj())
    eps=np.linalg.norm(O-np.kron(X,eta[:,None]))**2
    B=2*np.sqrt(eps)+r*t*defect
    for k in range(-r,r+1):
        b=abs(np.vdot(eta,eta*np.exp(1j*k*t*G)))
        assert b>=sqrt(3)/2-1e-10
        y=dag(X)@(np.exp(1j*k*t*K[:,None])*X)
        z=dag(U)@(np.exp(1j*k*t*E[:,None])*U)
        assert nuclear(y-z)*b<=B+1e-10
    actual=np.array([np.sum(abs(O.reshape(r,2,m,-1)[:,j])**2,axis=(0,1)) for j in range(2)])
    sim=np.zeros_like(actual)
    gram=align=0.
    for i in range(r):
        u=U[i:i+1]
        x=X[2*i:2*i+2]
        A=dag(u)@u
        D=dag(x)@x
        g=nuclear(A-D)
        assert g<=C[i]*B+1e-10
        gram+=g
        R=root(A);S=root(D)
        align+=np.linalg.norm(R-S)**2
        # Partial isometry extends the YES effect to the common space.
        l,sv,h=np.linalg.svd(x,full_matrices=False)
        P=l[:,sv>1e-10]@h[sv>1e-10]
        yes=P[1:2]
        sim[1]+=abs((yes@R).ravel())**2
        sim[0]+=abs(u.ravel())**2-abs((yes@R).ravel())**2
    tv=.5*np.sum(abs(sim-actual))
    assert abs(sim.sum()-1)<1e-8 and sim.min()>-1e-8
    assert tv<=eps/2+sqrt(align)+1e-7
    assert align<=gram+1e-7 and gram<=sum(C)*B+1e-8
    return tv,eps/2+sqrt(sum(C)*B)

count=good=0
for r in [2,3,4]:
    t=pi/(3*r)
    C=filters(np.arange(r),t)
    for m in [2,3,6]:
        for s in [0,1e-10,.005,.3]:
            for v in [0,1e-9,.002]:
                tv,b=trial(r,m,s,v,t,C)
                count+=1
                good+=int(b<1)
print(count,"instances, each with seven weighted columns and a binary pointer.")
print("Sinusoidal filters, characteristic estimates, Gram alignment and simulated table passed.")
print(good,"conservative bounds were below one. Large constants can erase predictive power.")
print("The tail and rotation tests use separate, sharper bounds.")
