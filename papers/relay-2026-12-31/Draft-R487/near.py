"""Direct calculations for the near-pairing proof and its failed precursor."""
from functools import lru_cache
import numpy as np
from math import pi,cos,sin,sqrt


def pairmax(good):
    @lru_cache(None)
    def cover(left):
        if len(left)<2:
            return 0
        i,*rest=left
        val=cover(tuple(rest))
        for j in rest:
            if good[i,j]:
                val=max(val,2+cover(tuple(k for k in rest if k!=j)))
        return val
    return cover(tuple(range(len(good))))


def check(ph,R,L,failed=False):
    h=len(ph)
    th=pi/L
    c=cos(th)
    A=1/(1-c)**2
    B=4*c*A
    K=L*L*(1-c)/(L*L*(1-c)-4)
    S=np.array([0,1,-1,0])/sqrt(2)
    J=np.kron(np.outer(S,S),np.eye(h))
    W=np.kron(np.eye(4).reshape(2,2,4).transpose(1,0,2).reshape(4,4),np.eye(h))
    U=np.kron(np.eye(2),R)
    F=W@U@W
    P=F@J@F.conj().T
    Q=U.conj().T@J@U
    M=(P+Q)/2
    D=(P-Q)/2
    def power(X,n):
        a=np.tile(np.exp(1j*n*ph),4)
        return a[:,None]*X*a.conj()
    def ip(X,Y):
        return np.vdot(X,Y).real/h
    def auto(X,n):
        return ip(X,power(X,n))
    y=[1-(ip(P,power(Q,n))+ip(Q,power(P,n)))/2 for n in range(3)]
    if failed:
        z=[1-(auto(P,n)+auto(Q,n))/2 for n in range(3)]
        old=1-A*y[2]+B*y[1]+A*(1+2*c*c)*y[0]
        test=1-A*z[2]+B*z[1]
        np.testing.assert_allclose([test,old],[9,8.5])
        print('Rejected separate comparison',round(test,2),'>',round(old,2))
    eps=1-A*(y[2]-y[0])+B*y[1]
    u=auto(M,L)
    delta=ip(D,D)
    X=M-power(M,L)
    def weights(Z):
        return (abs(Z.reshape(4,h,4,h))**2).sum(axis=(0,2))/h
    w=weights(X)/2
    phi=abs(np.angle(np.exp(1j*(ph[:,None]-ph))))
    r=2*A*(np.cos(phi)-c)**2-1-np.cos(L*phi)
    rho=(r*weights(M)).sum()
    assert min(delta,u,rho)>-1e-10 and rho+delta+u<=eps+1e-10
    assert abs(w.sum()+delta+u-1)<1e-10
    assert abs(w.sum(axis=0)-1/h).sum()<=delta+sqrt(max(0,u))+1e-10
    assert (w*(phi/th-1)**2).sum()<=K*rho+1e-9
    bound=1-sqrt((1+K)*max(0,eps))-K*max(0,eps)/.1**2
    actual=pairmax(abs(phi/th-1)<=.1)/h
    assert actual>=bound-1e-10
    return bound,actual


def scalar():
    for L in [3,4,5,6,7,8,10,16,32,64]:
        t=pi/L
        a=2*sin(t/2)**2
        k=L*L*a/(L*L*a-4)
        v=np.linspace(0,L,60001)
        z=2*np.sin(v*t/2)**2/a
        rho=2*(1-z)**2-2*np.cos(pi*v/2)**2
        assert np.min(k*rho-2*np.sin(pi*v/2)**2*(v-1)**2)>-1e-9
    print('Scalar inequality passed at 600010 grid entries.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    scalar()
    check(np.array([0.,pi]),np.eye(4).reshape(2,2,4).transpose(1,0,2).reshape(4,4),3,True)
    rng=np.random.default_rng(487)
    count=0
    for h in range(2,11):
        for L in [3,4,5,6,8,12]:
            R=np.linalg.qr(rng.normal(size=(2*h,2*h))+1j*rng.normal(size=(2*h,2*h)))[0]
            check(rng.uniform(-pi,pi,size=h),R,L)
            if h%2==0:
                base=rng.uniform(-pi,pi,size=h//2)
                ph=np.r_[base,base+pi/L+rng.normal(size=h//2)*1e-4]
                Z=np.kron(np.eye(2)[::-1],np.eye(h//2))
                R=np.kron(np.diag([1,0]),np.eye(h))+np.kron(np.diag([0,1]),Z)
                U=np.linalg.qr(rng.normal(size=(2*h,2*h))+1j*rng.normal(size=(2*h,2*h)))[0]
                H=U+U.conj().T
                e,v=np.linalg.eigh(H)
                R=R@(v*np.exp(1j*e*1e-8))@v.conj().T
                b,a=check(ph,R,L)
                count+=b>.5
    assert count>=10
    print('54 arbitrary and 30 near-ideal devices checked against maximum matching.')
    print('Near-ideal cases guaranteeing over half the levels at 10 percent tolerance',count)
