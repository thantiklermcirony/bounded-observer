"""Tests of the orientation, Choi and rounding steps, including non-CP maps."""
from itertools import product
import numpy as np
from tensors import T,X,Y,Z,I,dag,norm,close
from bounds import positive,pair

rng=np.random.default_rng(520)
def unit(d):
    q,r=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
    return q @ np.diag(np.diag(r)/np.abs(np.diag(r)))

def herm(d):
    out=[np.eye(d)/np.sqrt(d)]
    for j in range(1,d):
        out.append(np.diag([1.]*j+[-j]+[0.]*(d-1-j))/np.sqrt(j*(j+1)))
        for k in range(j):
            e=np.zeros((d,d),complex)
            e[j,k]=1/np.sqrt(2)
            out.extend([e+dag(e),1j*(e-dag(e))])
    return np.array(out)
def channel(U,t):
    return np.einsum('aij,bji->ab',t,U@t@dag(U)).real
def choi(L,t):
    d=len(t[0])
    return np.einsum('ab,bij,akl->jk il',L,t,t,optimize=True).reshape(d*d,d*d)
def polar(A):
    u,s,v=np.linalg.svd(A)
    return u@v
def rotate(O,Q):
    return np.einsum('ai,bj,ck,ijk->abc',O,O,O,Q,optimize=True)
def signatures(t):
    q=t[1:]
    g=np.einsum('aij,bjk,cki->abc',q,q,q,optimize=True)
    d=len(t[0]); n=d*d-1
    D,F=g.real,g.imag
    for tensor,c in [(F,d/2),(D,(d*d-4)/(2*d))]:
        x=tensor.reshape(n*n,n)
        close(x.T@x,c*np.eye(n))
    return D,F
def check(O,t,D,F):
    d=len(t[0]); n=d*d-1
    DP,FP=rotate(O,D),rotate(O,F)
    alpha=np.vdot(F,FP)/(n*d/2)
    z=FP-alpha*F
    h2=norm(D-DP)**2
    q=F.reshape(-1,n)
    L=q.T@z.reshape(-1,n)/(d/2)
    p=(q@L).reshape(z.shape)
    close(np.trace(L),0)
    assert np.vdot(p,np.rollaxis(p,2))<=norm(p)**2/2+1e-9
    assert norm(z)**2<=3*norm(z-p)**2+1e-9
    assert norm(z)**2<=12*(1-4/d**2)*h2+1e-9
    M=np.eye(n+1)
    M[1:,1:]=O
    J=choi(M,t)
    close(d**3-np.trace(J@J@J),h2/2+n*d*(1-alpha)/2)
    return h2,alpha,J

def split(M,t,D,F):
    d=len(t[0]);n=d*d
    cube=M@M@M
    delta=(n-np.trace(cube))/(d*(d+1))
    bound=positive(delta,d)
    assert bound is not None
    L=np.eye(n); L[1:,1:]=polar(M[1:,1:])
    k=bound['k']
    assert norm(L-M)<=k+1e-10
    h2,alpha,J=check(L[1:,1:],t,D,F)
    assert h2<=bound['H']+1e-10 and alpha>0
    val,vec=np.linalg.eigh(J)
    u=polar(vec[:,-1].reshape(d,d).T)
    U=channel(u,t)
    assert norm(U-L)<=bound['a']+1e-9
    assert norm(U@U@U-np.eye(n))<=bound['w']+1e-9
    # Fit one root of each cubic phase using the mean phase to unwrap the short arc.
    s,V=np.linalg.eig(u)
    center=np.angle(sum(s**3))
    phases=np.angle(s**3*np.exp(-1j*center))+center
    mid=(phases.max()+phases.min())/2
    assert phases.max()-phases.min()<np.pi/2
    V0=V@np.diag(s*np.exp(-1j*phases/3))@np.linalg.inv(V)
    close(V0@dag(V0),np.eye(d))
    close(V0@V0@V0,np.eye(d))
    error=norm(M-channel(V0,t))
    assert error<=bound['rho']+1e-9
    return error/bound['rho']

def exercise():
    anti=0; ratios=[]
    for d in [2,3,4,5,7]:
        t=herm(d);D,F=signatures(t)
        transpose=np.einsum('aij,bij->ab',t,t).real
        h,a,_=check(transpose[1:,1:],t,D,F)
        close([h,a],[0,-1])
        close(transpose@transpose,np.eye(d*d))
        assert norm(transpose@transpose@transpose-np.eye(d*d))>1
        n=d*d-1
        for _ in range(5):
            q=np.linalg.qr(rng.standard_normal((n,n)))[0]
            for o in [q,polar(np.eye(n)+0.01*q),polar(np.eye(n)+0.01*q)@transpose[1:,1:]]:
                check(o,t,D,F)
        omega=np.exp(2j*np.pi/3)
        for j in range(12):
            V=unit(d)
            phases=omega**(np.arange(d)%3)*np.exp(1j*1.e-5*rng.normal(size=d))
            U=V@np.diag(phases)@dag(V)
            A=channel(U,t)
            if j%2==0:
                B=transpose@channel(unit(d),t)
            else:
                B=np.zeros_like(A)
                B[:,0]=t[:,0,0].real*np.sqrt(d)
            p=10.**rng.uniform(-8,-6.6)
            M=(1-p)*A+p*B
            if np.linalg.eigvalsh(choi(M,t))[0]<-1.e-11:anti+=1
            ratios.append(split(M,t,D,F))
        print('dimension',d,'orientation reversal, 15 orthogonal perturbations and 12 noisy maps passed')
    assert anti>=25
    print(f'{anti} non-CP positive examples, largest actual/certified Frobenius error {max(ratios):.7f}')

def E(A,B):
    C=A@B
    return (np.eye(len(A))+C+A@C@A@A+A@A@C@A)/4

def check_pair():
    R=(I-1j*(X+Y+Z))/2
    U,V=np.kron(R,I),np.kron(dag(R)@X,I)
    A,B=channel(U,T),channel(V,T)
    ideal=E(A,B)
    close(ideal@ideal,ideal)
    close(np.trace(ideal),4.)
    tau=np.einsum('aij,bij->ab',T,T).real
    def r(L):return np.trace(L)/16
    def s(L):return (4*r(L)+1)/5
    for j in range(48):
        def change(U):
            W=unit(4)
            O=W@np.diag(np.exp(1j*rng.normal(size=4)*2.e-5))@dag(W)
            p=10**rng.uniform(-8,-7)
            noise=channel(unit(4),T)
            if j%2==0:noise=tau@noise
            return (1-p)*channel(O@U,T)+p*noise
        P,Q=change(U),change(V)
        U0=P@Q
        delta=1-min(s(P@P@P),s(Q@Q@Q),s(U0@U0))
        bal=max(abs(r(P)-.25),abs(r(Q)-.25))
        cap=max(0.,r(U0))
        mat=pair(delta,bal,cap)
        assert mat is not None and norm(E(P,Q)-ideal,ord=2)<=mat['twirl']
        if j%2:
            cp=pair(delta,bal,cap,True)
            assert cp is not None and norm(E(P,Q)-ideal,ord=2)<=np.sqrt(2)*cp['twirl']
    print('48 noisy pair checks against a known common partner passed')
if __name__=='__main__':
    exercise()
    check_pair()
