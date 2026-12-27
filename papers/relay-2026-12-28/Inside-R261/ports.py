"""A sharp one-pass bound. One empty outgoing mode per contact, no return."""
from math import exp,expm1,fsum,log1p,sqrt
from itertools import combinations
import numpy as np

def threshold(K,h):
    """Inputs h are upper bounds in units of negative log survival."""
    assert K>=1 and all(x>=0 for x in h)
    a=sorted(h,reverse=True)
    return min(fsum(a[k:])/(K-k) for k in range(K))

def split(r,g,H):
    assert r>0 and g>0 and r+g>=H
    # t = (exp(-r)-B)(exp(-g)-B) / (B(1-exp(-r))(1-exp(-g)))
    t=exp(H-r-g)*expm1(r-H)*expm1(g-H)/(expm1(-r)*expm1(-g))
    assert -1e-9<=t<=1+1e-9
    return min(1.,max(t,0.))

def design(K,h):
    H=threshold(K,h)
    g=[min(x,H) for x in h]
    assert abs(fsum(g)-K*H)<1e-11
    A=np.eye(K)
    Y=np.zeros((len(h),K))
    r=0.
    i=0
    mixes=0
    for j,x in enumerate(g):
        if x==0:continue
        assert i<K
        n=1 if r+x<=H+1.e-12*H else 2
        assert i+n<=K
        t=1. if n==1 else split(r,x,H)
        w=np.array([1.]) if n==1 else np.array([sqrt(t),sqrt(1-t)])
        v=w@A[i:i+n]
        Y[j]=sqrt(-expm1(-x))*v
        A[i:i+n]+=expm1(-x/2)*np.outer(w,v)
        if n==2:
            # Rotate only inside. The smaller residual singular value is done.
            U,s,_=np.linalg.svd(A[i:i+2],full_matrices=False)
            A[i:i+2]=(U.T@A[i:i+2])[::-1]
            assert abs(s[1]**2-exp(-H))<2e-11
            if 1e-10<t<1-1e-10:mixes+=1
        r+=x
        if r>=H-1.e-12*H:
            i+=1
            r=max(0.,r-H)
            if r<1.e-12*H:r=0.
    q=-expm1(-H)
    assert np.max(abs(A.T@A-exp(-H)*np.eye(K)))<3e-11
    assert np.max(abs(Y.T@Y-q*np.eye(K)))<3e-11
    if q>1e-8:
        # Coherent decoder, tested including halves of an entangled input.
        D=Y.T/sqrt(q)
        assert np.max(abs(D@D.T-np.eye(K)))<2e-10
        psi=np.eye(K)/sqrt(K)
        assert np.max(abs(D@Y@psi-sqrt(q)*psi))<2e-10
    return q,mixes

def random_device(K,h,rng):
    A=np.eye(K,dtype=complex)
    rows=[]
    for x in h:
        w=rng.normal(size=K)+1j*rng.normal(size=K)
        w/=np.linalg.norm(w)
        v=w.conj()@A
        rows.append(sqrt(-expm1(-x))*v)
        A+=expm1(-x/2)*np.outer(w,v)
    Y=np.array(rows)
    assert np.max(abs(A.conj().T@A+Y.conj().T@Y-np.eye(K)))<2e-11
    assert np.linalg.eigvalsh(Y.conj().T@Y)[0]<=-expm1(-threshold(K,h))+2.e-11

if __name__=='__main__':
    rng=np.random.default_rng(261)
    print('K  h caps  H  optimal escape  two-mode blends')
    for K,h in [(2,[1.,1.,1.]),(3,[6.,.12,.10,.08]),(3,[.1,6.,.12,.08]),
                (4,[.4,.2,.7]),(3,[.8,.7,.6,.5,.4]),(2,[0.,.7,.1,0.,.3])]:
        q,k=design(K,h)
        print(K,h,'%.8f %.9f'%(threshold(K,h),q),k)
    t=split(1,1,1.5)
    print('Three equal contacts. Middle blend weight %.9f.'%t)
    assert abs(t-0.235003712)<1e-8
    count=0
    for K in range(1,10):
        for rep in range(48):
            n=int(rng.integers(1,24))
            h=list(rng.integers(0,17,n)/10 if rep%2 else 10.**rng.uniform(-3,.4,n))
            q,m=design(K,h)
            random_device(K,h,rng)
            rng.shuffle(h)
            u,_=design(K,h)
            assert abs(u-q)<2e-11
            if n<=9:
                # Compare all subsets of contacts that an input subspace can avoid.
                v=min(fsum(h[i] for i in range(n) if i not in S)/(K-k)
                      for k in range(min(n,K-1)+1) for S in combinations(range(n),k))
                assert abs(v-threshold(K,h))<1e-12
            count+=1
    print(count,'schedules, shuffled copies, random complex devices and decoder checks passed.')
    for p in (.3,.01,.0001):
        K=8
        from math import ceil,log
        n=max(K,ceil(-K*log(20)/log1p(-p)))
        lo=-expm1((n-1)*log1p(-p)/K)
        hi=-expm1(n*log1p(-p)/K)
        assert lo<.95<=hi
        print('K=8, p=%.4g, first 95%% at %d: %.9f -> %.9f'%(p,n,lo,hi))
