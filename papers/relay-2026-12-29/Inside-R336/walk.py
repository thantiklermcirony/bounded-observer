"""Finite causal walk and trace-only stopping rule, without a promised gap."""
import numpy as np
from numpy.linalg import norm
from scipy.sparse import coo_matrix,eye
from resonance import apparatus,incidence_blocks,matrix,spectrum,measures,predict,areas

def dilation(T):
    n=len(T)
    assert norm(T-T.conj().T)<1e-13
    i,j=np.nonzero(T)
    hops=len(i)
    dim=hops+2*n
    perm=np.arange(hops)
    rev=np.argsort(i*n+j)
    dual=rev[np.searchsorted((i*n+j)[rev],j*n+i)]
    assert np.all(dual[dual]==perm)
    a=np.arange(n)
    slack=1-abs(T).sum(1)
    assert min(slack)>0
    A=coo_matrix((np.sqrt(np.r_[abs(T[i,j]),slack]),
                  (np.r_[perm,hops+a],np.r_[i,a])),shape=(dim,n)).tocsr()
    S=coo_matrix((np.r_[T[i,j]/abs(T[i,j]),np.ones(2*n)],
                  (np.r_[perm,hops+a,hops+n+a],np.r_[dual,hops+n+a,hops+a])),shape=(dim,dim)).tocsr()
    U=S@(2*A@A.T-eye(dim))
    assert norm((A.T@A).toarray()-np.eye(n))<1e-12
    assert norm((A.T@U@A).toarray()-T)<1e-12
    assert norm((U.conj().T@U-eye(dim)).data)<1e-11
    return A,U

def times(lam,U,N,power=1):
    # Fejer filter around the two branches near ±i. np.sinc includes pi.
    a=np.arcsin(np.clip(lam,-1,1))/np.pi
    return (abs(U)**2)@((np.sinc(N*a)/np.sinc(a))**(2*power))

def direct(A,U,N,power=1):
    init=A.toarray().astype(complex)
    z=init
    for _ in range(power):
        accum=np.zeros_like(z)
        for j in range(N):
            accum+=z
            z=-(U@(U@z))
        z=accum/N
    return np.sum(abs(z)**2,axis=0)

def interval(r,dimensions,noise=0.):
    lo,hi=[],[]
    for x,d in dimensions:
        y=np.minimum(1,r[x]+noise)
        slack=y.sum()-d
        assert slack>=-1e-11
        hi.append(y)
        lo.append(np.maximum(0,y-max(0,slack)))
    return np.concatenate(lo),np.concatenate(hi)

def infer(X,Y,ef,r,noise=0.):
    # The onsets are transition probabilities for one step, not amplitudes.
    n=X.shape[1]
    E=len(X)
    a,b=interval(r,[(slice(n),1),(slice(n,E),1),(slice(E,None),2)],noise)
    if a.min()<=0:return None
    def prod(R,l,h):
        K=abs(R)**2
        # Either endpoint is enough; intersect the two intervals.
        lo=(np.maximum(0,K-noise)*l).max(1)
        hi=np.where(K==0,np.inf,(K+noise)*h).min(1)
        assert np.all(hi>=lo-1e-11)
        return lo,hi
    u,v=prod(X,a[:n],b[:n])
    x,y=prod(Y,a[n:E],b[n:E])
    if min(u)<=0 or min(x)<=0:return None
    low=a[E:]*np.sqrt(x/v)
    high=b[E:]*np.sqrt(y/u)
    def area_bounds(z,w):
        j=np.roll(z,1,axis=1)
        return np.sqrt(np.maximum(0,2*(z*j).sum(1)-(w*w).sum(1))).sum()/4
    return area_bounds(low[ef],high[ef]),area_bounds(high[ef],low[ef])

def demo(kind,n,seed,physical=False):
    mesh,c,m,q=apparatus(kind,n,seed)
    X,Y=incidence_blocks(mesh,c,m,q)
    L=1.1*abs(matrix(X,Y)).sum(1).max()
    X/=L
    Y/=L
    T=matrix(X,Y)
    lam,V,h=spectrum(X,Y)
    ef=mesh[4]
    known,_=predict(ef,*measures(X,Y,h))
    print(kind,n,seed,'predicted ratio %.7f'%known)
    if physical:
        A,U=dilation(T)
        for k in [1,2,3,7,13,32,128,512]:
            calc=direct(A,U,k)
            assert np.max(abs(calc-times(lam,V,k)))<1e-11
        assert max(abs(direct(A,U,16,6)-times(lam,V,16,6)))<1e-11
        print('direct unitary',U.shape[0],'modes. All inputs at 8 deadlines agree to <1e-11.')
    for k in (8,32,128,512,2048,8192,32768,131072,524288):
        r=times(lam,V,k)
        assert min(r-h)>-1e-11
        rng=infer(X,Y,ef,r)
        if rng is None:
            print(k,'undecided')
            continue
        a,b=rng
        assert a-1e-10<=known<=b+1e-10
        print(k,'[%.7f,%.7f]'%(a,b))
        if b-a<a*.01:
            print('first tested width below 1% of lower bound at',k)
            break
    else:raise AssertionError('deadline')
    for k in (8,16,32,64,128,256,512,1024,2048):
        r=times(lam,V,k,6)
        rng=infer(X,Y,mesh[4],r)
        if rng is not None:
            a,b=rng
            assert a-1e-10<=known<=b+1e-10
            if b-a<a*.01:break
    else:raise AssertionError('power deadline')
    print('six averages, first tested width < 1%% at %d terms each, %d walk steps [%.7f,%.7f]'%(k,12*(k-1),a,b))
    noise=1e-6
    test=infer(X,Y,ef,r,noise)
    assert test and test[0]<known<test[1]
    print('with +/- 1e-6 probability intervals [%.7f,%.7f]'%test)
    return known

if __name__=='__main__':
    demo('even',3,0,True)
    demo('flipped',4,43)
    demo('flipped',5,0)
    demo('refined',4,8)
    print('Floating-point consistency checks. No experimental counts or interval certificate for rounding.')
