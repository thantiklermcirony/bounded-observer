"""Autonomous correction. Compare two time-independent Hamiltonians."""
import numpy as np
from math import cos, pi, sqrt, atan, tan
from itertools import product
opt=atan(tan(pi/6)/3)*3
unit=sqrt(3/7)
cap=(3+2*sqrt(2))/9

def modes(theta):
    j=np.arange(3)
    H=np.array([[0,1,np.exp(1j*theta)],[1,0,1],[np.exp(-1j*theta),1,0]])
    U=np.exp(-1j*np.outer(j,(2*pi*j+theta)/3))/sqrt(3)
    E=np.rint(2*np.cos((2*pi*j+theta)/3)/unit).astype(int)
    assert np.max(abs(H@U-U*E*unit))<1.e-12
    return dict(zip(E,U.T))

def test(n,s,timed):
    # Energies in units lambda. Tick separation 2 pi, hbar = 1.
    m=4*(n-1)+1
    g=modes(s*(pi-opt)); b=modes(opt)
    levels=[(j,e) for j in range(3) for e in (g if j==0 else b)]
    work=[0]+[q for q in (1,2) for j in (1,2) for l in range(n-1)]
    d=9*m
    def slot(j,e,r=0):return m*levels.index((j,e))+r
    def tag(q,j,l):return 1+(n-1)*(q*2+j-3)+l-1
    bare=np.array([r+e for j,e in levels for r in work])
    V=np.zeros((d,d),complex)
    freq=(np.arange(n)-(n-1)/2)/n
    F=np.exp(2j*pi*np.outer(np.arange(n),np.arange(n))/n)/np.sqrt(n)
    between=F@np.diag(freq)@F.conj().T
    for j,e in product((1,2),b):
        X=np.zeros((d,n),complex)
        X[slot(j,e),0]=1
        for l in range(1,n):
            i,h=tag(1,j,l),tag(2,j,l)
            if e==-2:X[slot(0,-3,i),l]=1
            if e==-1:X[slot(0,-3,h),l]=1
            if e==3:
                X[slot(0,2,i),l]=1/sqrt(2)
                X[slot(0,1,h),l]=s/sqrt(2)
        assert np.allclose(X.conj().T@X,np.eye(n))
        assert np.allclose(bare[:,None]*X,e*X)
        V+=X@(between+(0 if timed else .5-e)*np.eye(n))@X.conj().T
    assert np.linalg.norm((bare[:,None]-bare[None,:])*V)<1.e-10
    assert np.linalg.norm(V-V.conj().T)<1.e-10
    width=np.ptp(np.linalg.eigvalsh(V))
    assert abs(width-((n-1)/n+(0 if timed else 5)))<1.e-10
    E,U=np.linalg.eigh(V+np.diag(bare))
    R=np.array([j==0 and r!=0 for j,e in levels for r in work])
    group=np.split(np.arange(len(E)),np.flatnonzero(np.diff(E)>1.e-8)+1)
    for j in (1,2):
        initial=np.zeros((d,3),complex)
        for e,a in b.items():initial[slot(j,e)]=a.conj()
        def record(out):
            assert np.linalg.norm(out[3*m:][np.tile(np.arange(m)!=0,6),:])<1.e-9
            z=(out*R[:,None]).reshape(9,m,3)
            p=np.sum(abs(z)**2,axis=(0,1))
            y=sum(a[None,:]*z[levels.index((0,e))] for e,a in g.items())
            return np.array([p,np.sum(abs(y)**2,axis=0)])
        A=U.conj().T@initial
        for l in range(n+1):
            x=U@(np.exp(-2j*pi*l*E)[:,None]*A)
            p,q=record(x)
            assert np.max(abs(p-int(0<l<n)))<1.e-9
            assert np.max(abs(q-p*(cap if s==1 else 1/3)))<1.e-9
            if l in range(1,n):
                ix=[tag(t,j,l) for t in (1,2)]
                assert np.allclose(np.sum(abs(x.reshape(9,m,3)[:,ix,:])**2,axis=(0,1)),1)
        for t in [.73,1.42,5.1,9.3,12.44]:
            p,q=record(U@(np.exp(-1j*t*E)[:,None]*A))
            assert np.max(abs(p-(1-abs(np.exp(-1j*t*freq).mean())**2)))<1.e-9
            if not timed:assert np.max(abs(q-p*(cap if s==1 else 1/3)))<1.e-9
        p,q=sum(record(U[:,i]@A[i]) for i in group)
        assert np.max(abs(p-(n-1)/n))<1.e-9
        assert np.max(abs(q/p-(cap if s==1 and not timed else 1/3)))<1.e-9
    if n in [2,4,7]:
        print(n,'ticks per cycle, orientation',s,'timed' if timed else 'age independent',
              f'width {width:.7f}, ready {p[0]:.7f}, conditional retention {q[0]/p[0]:.9f}')

def arc(n):
    # Mean-zero polynomial and support at the roots, as in Clock.md.
    y=np.sin(pi*np.arange(1,n)/n)
    assert abs(np.dot(y[:-1],y[1:])-cos(pi/n)*np.dot(y,y))<1.e-10
    angles=pi*(2*np.arange(n)+1)/n
    w=np.exp(1j*np.outer(angles,np.arange(n)))
    assert np.max(abs(w.conj().T@w/n-np.eye(n)))<1.e-10
    assert np.max(abs((np.cos(angles)-cos(pi/n))*abs(w[:,:-1]@y)**2))<1.e-9

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    for n in range(2,81):arc(n)
    for args in product(range(2,8),(1,-1),(False,True)):test(*args)
    print('24 finite Hamiltonians passed. Arc and equality checks for n=2 through 80 passed.')
