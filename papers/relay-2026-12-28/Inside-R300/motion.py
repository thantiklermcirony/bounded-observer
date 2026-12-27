"""R300. Finite router, complete spectra and finite-window bounds."""
from itertools import product
from math import sqrt, cos, sin
import numpy as np

Z=np.diag([1.,-1.])
X=np.array([[0.,1.],[1.,0.]])
Y=1j*X@Z
I=np.eye(2)
D=np.eye(4)
A=[np.kron(Z,Y),np.kron(Z,X),np.kron(Y,I)]
G=np.kron(X,I)
Omega=1j*A[0]@A[1]@A[2]
B=Omega@A[2]
def ops(t):
    return np.linalg.norm(t,2)
def close(x,y,tol=2e-11):
    assert np.max(abs(np.asarray(x)-np.asarray(y)))<tol
def expm(M,t):
    v,U=np.linalg.eigh(M)
    return (U*np.exp(-1j*t*v))@U.conj().T
def rot(M,t):
    return cos(t)*D-1j*sin(t)*M
def lin(p):
    return sum(x*a for x,a in zip(p,A))
def resid(M,p):
    H=M+lin(p)
    F=H@H
    return F-np.trace(F)*D/4
def walk(p,h,order,M=G):
    W=rot(M,h)
    for i in order: W=W@rot(A[i],p[i]*h)
    return W
def packet(psi,j,chosen):
    arr=np.zeros((5,5,5,4),complex)
    sel=[slice(None)]*3
    if chosen:
        sel[j]=0
        arr[tuple(sel)]=psi/5
    else:
        arr[0,0,0]=psi
    for i in (2,1,0):
        arr=sum(np.roll(arr@((D+s*A[i])/2).T,s,axis=i) for s in (-1,1))
    return np.sum(abs(arr)**2,axis=-1)

def main():
    close(Omega@Omega,D)
    close(B@B,D)
    J=-np.kron(Z,I)
    T=(D-1j*np.kron(X,X))@(D-1j*np.kron(I,Z))/2
    close(J@A[-1],1j*G)
    for i,a in enumerate(A):
        close(J@a@J,(-1 if i==2 else 1)*a)
        for j,b in enumerate(A):
            close(a@b+b@a,(i==j)*2*D)
    rho0=(D+sum(A)/sqrt(3))/4
    f=[]
    simultaneous=[]
    for w in product((1,-1),repeat=3):
        rho=rho0
        for letter in w:
            V=T if letter==1 else J@T
            rho=V@rho@V.conj().T
        close(rho,(D+lin(w)/sqrt(3))/4)
        val,vec=np.linalg.eigh(rho)
        for j,bit in enumerate(w):
            for chosen,target in [(True,f),(False,simultaneous)]:
                P=sum(r*packet(z,j,chosen) for r,z in zip(val,vec.T))
                close(P.sum(),1.)
                target.append(np.take(P,bit,axis=j).sum())
    close(f,(1+1/sqrt(3))/2)
    assert np.mean(simultaneous)<=.75+1.e-11
    print('Finite grid 5^3. Each of 24 late launches %.9f. All localized mean %.9f.'%
          (min(f),np.mean(simultaneous)))
    axes=range(3)
    for a in axes:
        for phi in np.linspace(-3,3,21):
            q=np.eye(3)[a]*phi
            close(walk(q,1,axes),walk(q,1,reversed(axes)))
            close(walk(q,1,axes),rot(G,1)@rot(A[a],phi))
    mix=[.7,-.4,.2]
    diff=ops(walk(mix,1,axes)-walk(mix,1,reversed(axes)))
    assert diff>.5
    print('All 63 axis comparisons agree. Mixed phase operator difference %.8f.'%diff)
    for i in range(-20,21):
        for j in range(-20,21):
            p=np.array([i/10,j/10,0])
            close(np.linalg.eigvalsh(G+lin(p)),np.linalg.eigvalsh(B+lin(p)))
            close(resid(B,p),0.)
    for z in range(-200,201):
        u=z/100
        for r in (0.,.3,1.):
            p=np.array([r,0,u])
            h,l=sqrt(r*r+(u+1)**2),sqrt(r*r+(u-1)**2)
            close(np.linalg.eigvalsh(B+lin(p)),sorted([-h,-l,l,h]))
            close(ops(resid(B,p)),2*abs(u))
            close((G+lin(p))@(G+lin(p)),(1+r*r+u*u)*D)
    print('1681 planar agreement checks. Last anchor absolute energies',
          'gap sqrt(2), split 0 and 2.')
    rng=np.random.default_rng(300)
    for _ in range(100):
        a=rng.standard_normal((4,4))+1j*rng.standard_normal((4,4))
        M=(a+a.conj().T)/2
        p=rng.normal(size=3)
        coeff=np.r_[1-p.sum(),p]
        F=[resid(M,q) for q in np.vstack([np.zeros(3),np.eye(3)])]
        close(resid(M,p),sum(c*f for c,f in zip(coeff,F)))
        assert ops(resid(M,p))<=sum(abs(c)*ops(f) for c,f in zip(coeff,F))+1e-12
        M=lin(p)+.6*G+.8j*Omega@G
        q=rng.normal(size=3)
        close((M+lin(q))@(M+lin(q)),(1+np.sum((p+q)**2))*D)
    print('100 affine interpolations and shifted mass laws verified.')
    p=np.array([.2,-.3,.4])
    L=sum(abs(p))
    exact=expm(G+lin(p),1)
    for m in (4,16,64,256,1024):
        W=np.linalg.matrix_power(walk(p,1/m,axes),m)
        err=ops(W-exact)
        cap=(1+2*L+8*L**2+ops(G+lin(p))**2)/(2*m)
        assert err<cap
        print('Ticks %4d   error %.8f   bound %.8f'%(m,err,cap))
    ab=[-1.,1.,sqrt(2.),sqrt(2.)]
    assert np.prod(ab)<0
    print('Split spectrum has a negative limiting rectangle. Product %.6f.'%np.prod(ab))

if __name__=='__main__':
    main()
