"""Exact path spectra, noncommuting load and independent dense finite calculations."""
from math import log,cos,sin,sqrt,pi,exp,ceil
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import expm
from transport import julia

def adj(M):return M.conj().T
def K(x,y):return np.kron(x,y)
def E(n):return np.eye(n,dtype=complex)
def Xclose(x,y,eps=6.e-11):
    assert np.max(np.abs(np.asarray(x)-np.asarray(y))) < eps
def clock(L):
    d=L+1
    N=np.diff(np.eye(d),axis=0)
    A=N.T@N
    B=A.copy();B[0,0]+=1
    return A,B

def modes(L):
    N=L+1
    k=np.arange(N)
    a=pi*k/N
    b=pi*(k+.5)/(N+.5)
    u=2*np.cos(a/2)**2/N
    u[0]=1/N
    v=2*np.cos(b/2)**2/(N+.5)
    return 4*np.sin(a/2)**2,u,4*np.sin(b/2)**2,v
def thermal(L,beta,D=None,load=None):
    if D is None:D=2*(L+1)
    a,u,b,v=modes(L)
    def profile(x):
        if load is None:return np.exp(-beta*x)
        G,R=load
        return np.array([np.trace(expm(-beta*(G+i*R))).real for i in x])
    A,B=profile(a),profile(b)
    za,zb=A.sum(),B.sum()
    r,s=A@u,B@v
    return (r-s)/(za+(D-1)*zb),(r-s)/(r+(D-1)*s),(r+(D-1)*s)/(za+(D-1)*zb)
def cross(L,value=.5):
    f=lambda t:thermal(L,t)[1]-value
    return brentq(f,.01,(L+2)**2*(log(L+2)+10))
def make_gate(A,B,j,L):
    n=len(A)
    D=2*(L+1)
    q=n*n
    U=E(D*q)
    for arm,op in enumerate([K(A,E(n)),K(E(n),B)]):
        ix=np.arange(D*q).reshape(2,L+1,q)[arm,[0,j]].ravel()
        U[np.ix_(ix,ix)]=julia(op)
    Xclose(adj(U)@U,E(D*q))
    return U
def model(aw,bw):
    n=len(aw[0]);q=n*n
    L=len(aw);D=2*(L+1);d=D*q
    assert L==len(bw)
    start=E(d)[:,:q]
    other=np.roll(start,(L+1)*q,axis=0)
    P=(start+other)@adj(start+other)/2
    S=start@adj(other)+other@adj(start)
    H=np.zeros(((L+1)*d,(L+1)*d),dtype=complex)
    H[:d,:d]=E(d)-P
    a,b=E(n),E(n)
    for i,(A,B) in enumerate(zip(aw,bw),1):
        a=A@a;b=B@b
        U=make_gate(A,B,i,L)
        lo=slice((i-1)*d,i*d);hi=slice(i*d,(i+1)*d)
        H[hi,lo]=-U;H[lo,hi]=-adj(U)
        H[lo,lo]+=E(d);H[hi,hi]+=E(d)
    return H,S,float((np.trace(a)*np.trace(b).conj()).real/q)
def dense(aw,bw,beta,load=None):
    L=len(aw);H,S,g=model(aw,bw)
    q=len(aw[0])**2;D=2*(L+1)
    ev=np.linalg.eigvalsh(H)
    a,u,b,v=modes(L)
    Xclose(ev,np.sort(np.r_[np.repeat(a,q),np.repeat(b,q*(D-1))]))
    if load is not None:
        G,R=load
        H=K(E(len(H)),G)+K(H,R)
        S=K(S,E(len(G)))
    state=expm(-beta*H)
    Z=np.trace(state).real
    rho=state[-len(S):,-len(S):]/Z
    signal=np.trace(S@rho).real
    h,vis,ready=thermal(L,beta,D,load)
    Xclose(signal,h*g);Xclose(np.trace(rho),ready);Xclose(signal/ready,g*vis)
    print('dim',len(H),'ideal %.8f raw %.8f ready %.8f conditioned %.8f recovered %.8f'%(
       g,signal,ready,signal/ready,signal/h))
    return signal,Z,(np.trace(H@state)/Z).real
def examples():
    d=E(2);p=np.diag([1.,0.]);a=np.diag([1,1j]);b=np.diag([1,-1]);plus=np.ones((2,2))/2
    G=np.array([[.15,.14],[.14,.25]]);R=np.diag([.2,1.2])
    assert min(np.linalg.eigvalsh(G))>0 and np.linalg.norm(G@R-R@G)>.1
    for load in [None,(G,R)]:
        print('load','noncommuting' if load else 'none')
        tests=[([d,d],[d,d]),([a,d],[d,d]),([b,d],[d,d]),
               ([a,p],[plus,b]),([a,p],[plus,a]),([p,plus],[plus,p]),([-a,p],[d,d])]
        results=[dense(x,y,12,load) for x,y in tests]
        for _,Z,energy in results:Xclose([Z,energy],results[0][1:])
        print('common partition and mean energy %.7f %.7f'%results[0][1:])
    # Sign of the output is reversed if both routes are compared with a pi-shifted splitter.
    H,S,g=model([a,d],[d,d]);L=2;size=len(S)
    Q=np.zeros_like(H);Q[-size:,-size:]=S
    # A small unmatched local field on the signal apparatus (reference left alone).
    for eta in (0.,.0001,.001,.01):
        rho=expm(-12*(H+eta*Q));rho/=np.trace(rho)
        print('unmatched readout field %.4f inferred %.8f'%(eta,np.trace(Q@rho).real/thermal(L,12)[0]))
def sweep():
    for L in [1,2,3,7,15,63]:
        for C,(e,r) in zip(clock(L),[modes(L)[:2],modes(L)[2:]]):
            x,U=np.linalg.eigh(C)
            Xclose(x,e);Xclose(U[-1,:]**2,r)
    print('L D beta50 beta90 raw50 ready50 scaled50')
    for L in (1,2,3,7,17,31,127,511,2047,8191):
        D=2*(L+1)
        x=cross(L);y=cross(L,.9)
        h,v,r=thermal(L,x)
        print(L,D,'%.6g %.6g %.9g %.9g %.6f'%(x,y,h,r,x*pi**2/(4*(L+1.5)**2)-log(2*D)))
    print('scaled x=0: conditional, (L+1) raw, (L+1) ready')
    for L in [3,7,31,255,2047,16383]:
        D=2*(L+1)
        h,v,r=thermal(L,4*(L+1.5)**2*log(2*D)/pi**2)
        print(L,'%.7f %.7f %.7f'%(v,h*(L+1),r*(L+1)))
if __name__=='__main__':
    examples()
    sweep()
