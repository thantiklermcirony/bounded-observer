"""Clock and signal. Four readings with and without a larger hidden space."""
from fractions import Fraction as F
from math import sqrt
import numpy as np
from ticks import observe


def criterion(p,q,s,e):
    tol=1e-9
    if not all(-tol<=v<=1+tol for v in (p,q,s,e)):return 0
    if p>=1-tol:return 1 if min(q,s,e)>1-tol else 0
    L=1-p
    z=(q+e)/2-p*p
    if not -tol<=z<=L*L+tol or (q-e)**2>16*p*p*z+tol:return 0
    r=max(0,L-z/L)
    m=sqrt(max(0,(1-r)**2-(p-q)**2/L))
    if abs(sqrt(max(s,0))-m)>r+tol:return 0
    if r<tol:return 2
    return 3 if sqrt(max(0,s))>=abs(m-r)-tol else 4


def realize(p,b,c):
    a=sqrt(p)
    A=np.array([[1,a,b,c],[a,1,a,b],[b.conjugate(),a,1,a],
                [c.conjugate(),b.conjugate(),a,1]],complex)
    d,V=np.linalg.eigh(A)
    assert min(d)>-1e-10
    keep=d>1e-9
    X=np.diag(np.sqrt(d[keep]))@V[:,keep].conj().T
    # Map the first three columns to the last three. A unitary polar
    # factor gives a full extension, including dependent cases.
    u,_,v=np.linalg.svd(X[:,1:]@X[:,:3].conj().T)
    U=u@v
    assert np.max(abs(U@X[:,:3]-X[:,1:]))<1e-7
    return U,X[:,0]


def measure(U,x):
    y=U@x
    z=U@y
    echo=U@(y-2*np.vdot(x,y)*x)
    return tuple(abs(np.vdot(x,t))**2 for t in (y,z,U@z,echo))


if __name__=='__main__':
    p,q,s=observe(F(1,4),F(-4,5),F(1,2))[1:4]
    e=F(53,80)
    L=1-p
    D=L*(1-s)-(p-q)**2
    assert D==F(265629375,10**9) and 2*(L*L+p*p)==q+e
    assert criterion(p,q,s,e)==0
    print('Independent two-tick mixture:',p,q,s,e,'D',D)
    # Coherent imitation of the first three.
    b=sqrt(q)
    r=L-(b-p)**2/L
    C=sqrt(p)*(p+2*(b-p)-(b-p)**2/L)
    cr=(s+C*C-r*r)/(2*C)
    c=complex(cr,sqrt(s-cr*cr))
    U,x=realize(p,b,c)
    data=measure(U,x)
    assert max(abs(y-z) for y,z in zip(data,(p,q,s,(b-2*p)**2)))<1e-10
    assert criterion(*data)==len(x)==3
    print('Three-site unitary:',*('%.8f'%v for v in data))
    for n in range(1,5):
        assert criterion(*measure(np.roll(np.eye(n),1,axis=0),np.eye(n)[0]))==n
    rng=np.random.default_rng(357)
    for n in range(2,10):
        for trial in range(80):
            U,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
            p,q,s,e=measure(U,np.eye(n)[0])
            L=1-p
            D=L*(1-s)-(p-q)**2
            delta=L*L+p*p-(q+e)/2
            assert -1e-10<=D<=4*delta+1e-10
            assert 1<=criterion(p,q,s,e)<=min(n,4)
    print('Minimum dimensions 1..4 and 640 unitary fixtures passed.')
    for k in (2,3,4,5):
        p=.25
        b=-.5*np.exp(1j*10**(-k/2))
        L=1-p
        r=L-abs(b-p)**2/L
        C=sqrt(p)*(p+2*(b-p)-(b-p)**2/L)
        c=C/abs(C)*(1-2*r)
        U,x=realize(p,b,c)
        p,q,s,e=measure(U,x)
        D=(1-p)*(1-s)-(p-q)**2
        delta=(1-p)**2+p*p-(q+e)/2
        assert abs(D/delta-4*(1-r))<1e-6
        print('Three dimensions, D/delta %.7f'%(D/delta))
