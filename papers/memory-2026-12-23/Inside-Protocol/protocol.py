"""Synthetic tests of a protocol certificate, independent of the earlier numerical scripts."""
import numpy as np
from math import pi,sqrt
from itertools import product
if not __debug__: raise RuntimeError('Use Python with assertions enabled')
rng=np.random.default_rng(82849)
kron=np.kron
I=np.eye(2)
Z=np.diag([1.,-1.])
def adj(X):return X.T.conj()
def close(a,b):np.testing.assert_allclose(a,b,atol=5e-10,rtol=5e-10)
def herm(n):
    M=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    M=M+adj(M)
    return M/np.linalg.norm(M,2)
def fun(a,f):
    e,V=np.linalg.eigh(a)
    return (V*f(e))@adj(V)
def prop(H,t):return fun(H,lambda x:np.exp(-1j*x*t))
def move(U,r):return U@r@adj(U)
def D(a,b):return np.trace(a@(fun(a,np.log)-fun(b,np.log))).real
def dist(a,b):return sum(abs(np.linalg.eigvalsh(a-b)))/2
def A(m,d):return m.reshape(2,d,2,d).trace(axis1=1,axis2=3)
def B(m,d):return m.reshape(2,d,2,d).trace(axis1=0,axis2=2)
def returnF(r,H,t,d):
    # Ordered correlations with no exterior operator.
    V=prop(H,t)
    E={(a,b):kron(np.outer(I[a],I[b]),np.eye(d)) for a,b in product(range(2),repeat=2)}
    def pair(i,j,k,l):return np.trace(r@E[i,j]@adj(V)@E[k,l]@V)
    return sum(pair(i,j,k,l)*pair(j,i,l,k) for i,j,k,l in product(range(2),repeat=4))
def read(H,c):
    d=len(H)//2
    w=np.ptp(np.linalg.eigvalsh(H))
    h=pi/(8*w)
    raw=fun(-H/c,np.exp)
    r=raw/np.trace(raw).real
    u=A(r,d);v=B(r,d)
    tau=kron(u,v)
    K=-c*fun(tau,np.log)
    a,b=D(r,tau),D(tau,r)
    J=a+b
    close(J,np.trace((tau-r)@H)/c)
    F=returnF(r,H,h,d)
    # Cross-check the actual exchanged copies.
    V=prop(H,h)
    S=np.eye(len(H)**2).reshape(2,d,2,d,len(H)**2).transpose(2,1,0,3,4).reshape(len(H)**2,-1)
    T=kron(V,V)
    close(F,np.trace(kron(r,r)@S@adj(T)@S@T))
    beta=pi*(F*F).imag/(8*h*c)
    assert J-1e-10<=beta<=pi/2*J+1e-10
    L=2*w/c
    p,q=np.linalg.eigvalsh(tau),np.linalg.eigvalsh(r)
    assert np.max(abs(np.log(p[:,None]/q[None,:])))<=L+1e-10
    return r,u,v,K,max(beta,0.),L,a,b
def adaptive(d,eps):
    c=rng.uniform(.8,1.4)
    H=.45*kron(herm(2),np.eye(d))+.5*kron(I,herm(d))+eps*herm(2*d)
    r,u,v,K,beta,L,a,b=read(H,c)
    idealH=-c*fun(u,np.log)
    # Each key is a distinct history. Its matrix includes its probability.
    state={(): (r,u)}
    elapsed=0
    rmax=1/np.min(np.linalg.eigvalsh(u))
    Q=fun(u,lambda x:1/np.sqrt(x))
    prev=dist(r,kron(u,v))
    assert 2*prev**2<=a+1e-10
    envelope=0
    small=0
    for delay in (.04,.09,.13,.11):
        elapsed+=delay
        U=prop(H,delay);V=prop(idealH,delay)
        # Remove the same energy offset as the comparison unitary.
        H0=-c*fun(r,np.log)
        diff=prop(H0,delay)-prop(K,delay)
        risk=np.trace(kron(u,v)@adj(diff)@diff).real
        z=c*delay
        assert risk<=min(2*(z*z+z),z*z*(2+L))*b+1e-10
        fresh={}
        blank=np.zeros_like(u)
        for hist,(s,f) in state.items():
            # Different bases and feedback for every history. No postselection.
            rot=prop(herm(2),rng.uniform(.1,2.))
            for y in [0,1]:
                diag=np.sqrt(np.array([.85,.15]) if y else np.array([.15,.85]))
                instrument=prop(herm(2),rng.uniform(.1,2.))@np.diag(diag)@rot
                out=move(instrument,f)
                blank+=out
                fresh[hist+(y,)]=(move(U,move(kron(instrument,np.eye(d)),s)),move(V,out))
        state=fresh
        rr=np.max(np.linalg.eigvalsh(Q@blank@Q))
        assert rr<=rmax+1e-9
        full=sum(dist(s,kron(f,v)) for s,f in state.values())
        assert max(0,full-prev)**2<=rr*risk+1e-10
        prev=full
        diffHistory=sum(abs(np.trace(s)-np.trace(f)) for s,f in state.values())/2
        lab=sum(dist(A(s,d),f) for s,f in state.values())
        close(sum(np.trace(s) for s,f in state.values()),1)
        close(sum(np.trace(f) for s,f in state.values()),1)
        envelope+=sqrt(2*rr*(z*z+z))
        small+=sqrt(rr*(2+L))*z
        sharp=sqrt((.5+min(envelope,small)**2)*beta)
        total=sqrt((.5+(c*elapsed)**2*rmax*(2+L))*beta)
        assert diffHistory<=lab+1e-9 and lab<=full+1e-9 and full<=sharp+1e-7 and sharp<=total+1e-9
    return diffHistory,lab,total
def rare(E):
    P=np.diag([0,1])
    H=kron(P,E*I+Z)
    r,u,v,K,beta,L,a,b=read(H,1.)
    t=pi/2
    blank=np.ones((2,2))/2
    out=A(move(prop(H,t),kron(blank,v)),2)
    approx=move(prop(-fun(u,np.log),t),blank)
    err=dist(out,approx)
    p=np.exp(-E)*np.cosh(1)/(1+np.exp(-E)*np.cosh(1))
    close(a+b,p*(1-p)*np.tanh(1))
    assert err>=(1-p)/2-1e-11
    naive=sqrt((.5+t*t*(2+L))*beta)
    valid=sqrt((.5+t*t*(2+L)/np.min(np.linalg.eigvalsh(u)))*beta)
    assert naive<err<=valid
    return a+b,err,naive,min(1.,valid)
if __name__=='__main__':
    print('Calculated protocol comparisons. No physical data.')
    print('strength     max TV      max lab error     max duration bound')
    for eps in (0,.002,.02,.2):
        samples=np.array([adaptive(d,eps) for d in (2,3) for _ in range(12)])
        print(f'{eps:8.3f}     '+('      '.join(f'{x:.6g}' if x>=1e-6 else '<0.000001' for x in samples.max(axis=0))))
    print('96 adaptive trials, 384 waits and 1536 final branches checked.')
    print('Rare preparation with a hidden sign. Naive omits the preparation factor.')
    print('energy    entropy sum       lab error       naive       certified (capped)')
    for E in (10,14,18):
        J,err,naive,bound=rare(E)
        print(f'{E:4}       {J:.5e}       {err:.6f}       {naive:.6f}      {bound:.6f}')
