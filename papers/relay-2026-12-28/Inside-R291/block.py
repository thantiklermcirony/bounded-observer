"""An interval test using only populations in its averaged form."""
from math import factorial,pi
from fractions import Fraction as F
import numpy as np
from nearclock import norm, evolve

def error(n,m,a):
    return a**m/factorial(m)+a**(n-m)/factorial(n-m)

def block(n,d,m,gates):
    k=n*d
    index=np.arange(k)//d
    U=np.eye(k,dtype=complex)
    gap=abs(index[:,None]-index)
    a=0.
    for H in gates:
        assert norm(H-H.conj().T)<1.e-12
        assert np.all(H[np.minimum(gap,n-gap)>1]==0)
        a+=np.ptp(np.linalg.eigvalsh(H))/2
        U=evolve(H)@U
    T=(abs(U.reshape(n,d,n,d))**2).sum(axis=(1,3))/d
    residual=error(n,m,a)
    single=np.trace(np.roll(T,-1,axis=0))/n
    cost=0.
    for j in range(n):
        for i in range(n):
            h=(i-1-j)%n
            cost+=min(h,n-h,m,n-m)*T[i,j]/n
    blocks=0.
    for start in range(n):
        r=(index-start)%n
        src=r<m
        dst=(r>=1)&(r<=m)
        active=r!=m
        Q=np.eye(k,dtype=complex)
        for H in gates:
            Q=evolve(H*active[:,None]*active[None,:])@Q
        # The m-1 interior readings must vanish in the compressed result.
        _,_,Y=np.linalg.svd(Q[np.ix_(dst&active,src)],full_matrices=True)
        basis=Y[-d:].conj().T
        assert norm(Q[np.ix_(dst,src)]@basis)<5.e-11
        assert norm((U-Q)[:,src]@basis)<=residual+5.e-11
        assert norm(U[np.ix_(dst,src)]@basis)<=residual+5.e-11
        leak=np.linalg.norm(U[np.ix_(~dst,src)],'fro')**2/d
        assert leak>=1-residual**2-5.e-11
        blocks+=leak/n
    assert abs(cost-blocks)<1.e-10
    assert cost<=min(m,n-m)*(1-single)+1.e-10
    return cost,single

def validate():
    rng=np.random.default_rng(291)
    cases=0
    for n,d in ((5,1),(7,2),(12,1),(12,2),(13,2)):
        idx=np.arange(n*d)//d
        gap=abs(idx[:,None]-idx)
        for action in (1.,4.):
            path=[]
            for t in (.2,.3,.5):
                Z=rng.normal(size=gap.shape)+1j*rng.normal(size=gap.shape)
                H=(Z+Z.conj().T)*(np.minimum(gap,n-gap)<=1)
                path.append(H*(t*action/np.ptp(np.linalg.eigvalsh(H))))
            for m in range(1,n):
                block(n,d,m,path)
                cases+=n
    print(cases,'intervals, including cuts on both sides of halfway.')
    H=np.zeros((12,12),complex)
    H[0,1]=H[1,0]=pi/2
    assert abs(evolve(H)[1,0])>1-1.e-12
    block(12,1,6,[H])
    n=16
    F0=np.exp(2j*pi*np.outer(np.arange(n),np.arange(n))/n)/np.sqrt(n)
    H=(F0*(2*pi*np.arange(n)/n))@F0.conj().T
    assert norm(evolve(H)-np.roll(np.eye(n),1,axis=0))<1.e-11
    assert abs(H[0,n//2])>.1
    assert error(n,8,np.pi*(n-1)/n)<.3
    print("One neighboring swap passed. Dense exact shift refutes dropping range.")
    for a in (F(1,2), F(2)):
        e=error(12,6,a)
        z=1-e*e
        print("N=12, m=6, A=",2*a,"error amplitude <=",e)
        print("miss floor",z,"%.12f"%float(z))
        print("mean advance ceiling",1-z/6,"%.12f"%float(1-z/6))

    e=error(12,5,F(2))
    assert 1-(1-e**2)/5==F(405364,496125)
    print("N=12, m=5, A=4. Mean advance ceiling",1-(1-e**2)/5)

if __name__=='__main__':validate()
