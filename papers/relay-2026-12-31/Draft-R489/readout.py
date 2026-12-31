"""Sharp and imperfect path readout, calculations only, no measurements."""
from math import pi,cos,sqrt
import numpy as np

tol=2e-9
norm=lambda a:np.linalg.norm(a,ord=2)


def increments(n):
    m=n//2
    if n%2==0:
        return np.array([1/m if j%2==0 else 0 for j in range(n-1)])
    return np.array([((m-i//2) if i%2==0 else i//2+1)/(m*(m+1)) for i in range(n-1)])


def run(n,rng):
    U=np.eye(n,k=1)
    A=U+U.T
    K=U-U.T
    D=np.diag(np.r_[[0],np.cumsum(increments(n))])
    L=sqrt((n//2)*((n+1)//2))
    S=sum(abs(cos(pi*l/(n+1))) for l in range(1,n+1))
    assert abs(norm(A@D-D@A)*L-1)<tol
    assert abs(D[-1,-1]-1)<tol and min(np.diag(D))>=0
    assert S>L+1e-6 if n>3 else abs(S-L)<tol
    a=np.real((1j)**np.arange(n))
    b=np.imag((1j)**np.arange(n))
    for _ in range(3):
        Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        F=Z+Z.conj().T
        F/=2*norm(F)
        F+=np.eye(n)/2
        J=A@F-F@A
        delta=F[-1,-1]-F[0,0]
        assert abs(np.vdot(K,J)-2*delta)<tol
        assert abs(delta)<=S*norm(J)+tol
        F[:,[0,-1]]=0
        F[[0,-1]]=0
        F[-1,-1]=1
        J=A@F-F@A
        assert abs(a@J@b-1)<tol
        assert norm(J)*L>=1-tol

    left,s,right=np.linalg.svd(K)
    Q=(left*(s>1e-9))@right
    assert abs(S-s.sum()/2)<tol
    e,V=np.linalg.eigh(A)
    diff=e[:,None]-e
    np.fill_diagonal(diff,1)
    X=V@((V.T@Q@V)/diff)@V.T
    assert norm(X-X.T)<tol and norm(X+X[::-1,::-1])<tol
    assert norm(A@X-X@A-Q)<tol and abs(X[-1,-1]-X[0,0]-S)<tol
    threshold=S/(2*norm(X))
    G=np.eye(n)/2+X/(2*norm(X))
    ev=np.linalg.eigvalsh(G)
    assert abs(ev[0])<tol and abs(1-ev[-1])<tol
    assert abs(norm(A@G-G@A)-threshold/S)<tol
    if n>3:
        assert threshold<1
        assert np.linalg.eigvalsh(np.eye(n)/2+(threshold+1)*X/(2*S))[0]<0
    if n==4:
        M=np.array([[-5,0,-1,0],[0,-2,0,1],[-1,0,2,0],[0,1,0,5]])/10
        assert norm(X/S-M)<tol
        assert abs(threshold-(5*sqrt(53)-15)/22)<tol
    return L,S,threshold


def four(d,x,r):
    a=(1-d)/2
    b=.5-2*x+r
    return np.array([[a,0,-x,0],[0,b,0,x],[-x,0,1-b,0],[0,x,0,1-a]])


def profile(rng):
    A=np.eye(4,k=1)+np.eye(4,k=-1)
    count=0
    for d in np.r_[np.linspace(0,1,101),np.linspace(.972,1,101)]:
        a=(1-d)/2
        x=min(d/10,a+sqrt(a*a+a/2))
        F=four(d,x,0)
        best=sqrt((d/2-x)**2+4*x*x)
        assert min(np.linalg.eigvalsh(F))>-tol and max(np.linalg.eigvalsh(F))<1+tol
        assert abs(norm(A@F-F@A)-best)<tol
        for i in range(16):
            b=rng.uniform(0,1)
            cap=sqrt(min(a*(1-b),b*(1-a)))
            y=rng.uniform(-cap,cap)
            r=b-.5+2*y
            V=four(d,y,r)
            p=norm(A@V-V@A)
            assert abs(p-sqrt((d/2-y+r)**2+(r-2*y)**2)-abs(r))<tol
            assert p>=best-tol
            count+=1
    print('Four-site optimizer checks',202,'admissible alternatives',count)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    rng=np.random.default_rng(15488)
    print('Sites diagonal_distance all_effects_distance contrast_threshold')
    for n in range(2,65):
        result=run(n,rng)
        if n in (2,3,4,5,6,8,16,32,64):
            print(n,*[format(x,'.8f') for x in result])
    print('All 63 sizes, 189 complex effects and 189 sharp endpoint compressions passed.')
    print('Four sites, contrast 0.96. Diagonal and coherent prices',.96/2,format(.96/sqrt(5),'.8f'))
    profile(rng)
