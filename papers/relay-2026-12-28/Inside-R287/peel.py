"""Preliminary R287 test of the alternating-word comparisons.
Columns act on input vectors. Words are physical time order.
"""
import numpy as np
from math import pi
from itertools import product

def model(s):
    h=np.sqrt(2/(s+2))*np.sin(pi*np.arange(1,s+2)/(s+2))
    t=1/(2*np.cos(pi/(2*(s+2))))
    up=np.diag(t*np.sqrt(h[1:]/h[:-1]),-1)
    down=np.diag(t*np.sqrt(h[:-1]/h[1:]),1)
    return [t*np.eye(s+1),t*np.eye(s+1),up,down],np.diag(h*h),np.arange(s+1)

def join(sizes,offsets,seed):
    rng=np.random.default_rng(seed)
    M=[model(s) for s in sizes]
    z=np.concatenate([x[2]+d for x,d in zip(M,offsets)])
    n=len(z)
    U=np.eye(n,dtype=complex)
    for k in set(z):
        r=np.where(z==k)[0]
        U[np.ix_(r,r)]=np.linalg.qr(rng.normal(size=(len(r),len(r)))+1j*rng.normal(size=(len(r),len(r))))[0]
    mats=np.zeros((5,n,n),complex)
    a=0
    for A,p,q in M:
        v=np.exp(2j*pi*rng.random())
        ix=slice(a,a+len(q))
        mats[:4,ix,ix]=v*np.array(A)
        mats[4,ix,ix]=p/len(sizes)
        a+=len(q)
    X=U@mats@U.conj().T
    return list(X[:4]),X[4],z

def tests(s):
    yield 'h','k'
    for a,b in [('u','d'),('d','u')]:
        yield 'h'+a,a+'h'
        for j in range(1,s+1):
            yield a*j+b*j+a,a*j+b*(j-1)+'hh'

def vector(A,w):
    v=np.eye(len(A[0]))
    for l in w:v=A['hkud'.index(l)]@v
    return v

def compare(A,r,s):
    out=[]
    for v,w in tests(s):
        d=vector(A,v)-vector(A,w)
        out.append(np.trace(d@r@d.conj().T).real/2)
    return np.array(out)

def verify(A,r,z):
    assert np.max(abs(sum(x.conj().T@x for x in A)-np.eye(len(z))))<2e-12
    assert np.max(abs(sum(x@r@x.conj().T for x in A)-r))<2e-12
    assert np.linalg.eigvalsh(r).min()>1e-9
    for x,m in zip(A,(0,0,1,-1)):
        assert np.max(abs((z[:,None]-z-m)*x))<1.e-12

def hold(A,r):return np.trace(A[0]@r@A[0].conj().T).real

def peel(A,z,s):
    # Check the longest-run invariant chain recovered in a scrambled basis.
    a=A[2]
    j=max(i for i in range(s+1) if np.linalg.norm(np.linalg.matrix_power(a,i))>1.e-9)
    for k in set(z):
        p=np.where(z==k)[0]
        _,U=np.linalg.eig(A[0][np.ix_(p,p)])
        for u in U.T:
            v=np.zeros(len(z),complex)
            v[p]=u
            f=np.linalg.matrix_power(a,j)@v
            if np.linalg.norm(f)<1.e-8:continue
            v=f/np.linalg.norm(f)
            t=np.vdot(v,A[0]@v)
            chain=[v]
            for _ in range(j):
                v=A[3]@v/t
                chain.append(v/np.linalg.norm(v))
            W=np.array(chain[::-1]).T
            for x,y in zip(A,model(j)[0]):
                assert np.max(abs(x@W-W@y*(t/abs(t))))<1e-8
                assert np.max(abs(W@W.conj().T@x-x@W@W.conj().T))<1e-8
            return j
    raise AssertionError()

if __name__=='__main__':
    count=0
    for s in range(1,9):
        for seed in range(6):
            for sizes in [[s,s,s],[s,s-1,s//2,0],[s-1,s-1,0]]:
                A,r,z=join(sizes,[0 if k==s else s-k for k in sizes],seed)
                verify(A,r,z)
                assert np.max(abs(compare(A,r,s)))<1e-20
                assert abs(hold(A,r)-sum(1/(4*np.cos(pi/(2*(k+2)))**2) for k in sizes)/len(sizes))<1e-12
                assert peel(A,z,s)==max(sizes)
                count+=1
    print("Scrambled stationary sources, selected longest chain, checks passed",count)
    # A deterministic round trip with no holds fools every check below maximum length.
    for s in range(1,9):
        n=2*s
        z=np.array(list(range(s+1))+list(range(s-1,0,-1)))
        T=np.roll(np.eye(n),1,axis=0)
        A=[0*T,0*T,T*(z[:,None]>z),T*(z[:,None]<z)]
        r=np.eye(n)/n
        verify(A,r,z)
        assert max(compare(A,r,s-1))==0 and max(compare(A,r,s))>0
    print("Deterministic memory cycle, omitted top reversal test fails to see it, S=1..8")
