"""R485. Exact delay calculations, with independent numerical Choi checks."""
from math import comb, factorial, sqrt
from fractions import Fraction as Q
from itertools import product
import numpy as np


def split(d,e,reverse):
    assert d<=e
    p,q=d-1,e-1
    if reverse:
        q=min(q,p+1)
    n=p+q
    z=(-1 if reverse and p<q else 1)
    left,right=[],[]
    for j in range(n):
        w=z*(-1)**j*comb(n-1,j)
        if (w>0 if reverse else j<p): left.append((j,w))
        else: right.append((j,-w))
    assert [len(left),len(right)]==[p,q]
    if reverse: assert all(w>0 for j,w in left+right)
    length=n+1
    assert length==(min(d+e-1,2*d) if reverse else d+e-1)
    return left,right,length,z


def moments(part,t):
    return sum(w*j**t for j,w in part)


def exact(part,signs,eps):
    # A diagonal rescaling of each occupied coordinate makes a=eps and b=w*eps,
    # including the symmetric square-root realization. The top entry is unchanged.
    x=Q(1)
    u=[Q(0)]*len(part)
    for s in signs:
        x,u=(x+s*eps*sum(y*w for y,(j,w) in zip(u,part)),
             [eps*(s*x+j*y) for y,(j,w) in zip(u,part)])
    return x/2**len(signs)


def full(d,e,rev):
    a,b,l,z=split(d,e,rev)
    eps=Q(1,128)
    coefficient=z*factorial(l-2)*(-1)**(l-2)*eps**l
    for t in range(1,l+1):
        acc=[Q(0),Q(0)]
        endpoint=Q(0)
        distance=Q(0)
        for s in product([-1,1],repeat=t):
            x,y=exact(a,s,eps),exact(b,s,eps)
            assert min(x,y)>=0
            acc[0]+=x
            acc[1]+=y
            assert exact(a,s[::-1],eps)==x
            assert exact(b,s[::-1],eps)==y
            assert x-y==(Q(0) if t<l else s[0]*s[-1]*coefficient/2**l)
            if s[0]==s[-1]:endpoint+=x-y
            # Identity/Z word Choi states are orthogonal, compute the squared distance.
            distance+=(x-y)**2
        assert acc==[1,1]
        assert endpoint==(0 if t<l else coefficient/2)
        assert distance==(0 if t<l else coefficient**2/2**l)
    print('linear dimensions',d,e,'| adjoint',rev,'| first difference',l,
          '| endpoint gap',abs(endpoint))


def basis(h):
    a=[np.eye(h)/sqrt(h)]
    for i in range(1,h):
        a.append(np.diag([1]*i+[-i]+[0]*(h-i-1))/sqrt(i*(i+1)))
        for j in range(i):
            t=np.zeros((h,h),complex)
            t[i,j]=1/sqrt(2)
            a.extend([t+t.T,1j*(t-t.T)])
    F=np.array(a)
    assert F.shape==(h*h,h,h)
    assert np.allclose(F.reshape(h*h,-1)@F.reshape(h*h,-1).conj().T,np.eye(h*h))
    return F


def physical(h,part,eps,rev):
    F=basis(h)
    n=h*h
    A=[]
    for s in (-1,1):
        M=np.zeros((n,n))
        M[0,0]=1
        for i,(j,w) in enumerate(part,1):
            M[i,i]=eps*j
            M[i,0]=eps*s*(sqrt(w) if rev else 1)
            M[0,i]=eps*s*(sqrt(w) if rev else w)
        M=M/2
        C=sum(M[i,j]*np.kron(F[j].T,F[i]) for i,j in zip(*np.nonzero(M)))
        assert np.linalg.eigvalsh(C).min()>1e-9
        if rev: assert np.allclose(M,M.T)
        A.append(C)
    C=sum(A).reshape(h,h,h,h)
    for ax in [(0,2),(1,3)]:
        assert np.allclose(C.trace(axis1=ax[0],axis2=ax[1]),np.eye(h))


if __name__=='__main__':
    count=0
    for d in range(1,21):
        for e in range(max(d,2),21):
            for rev in [False,True]:
                a,b,l,z=split(d,e,rev)
                assert all(moments(a,t)==moments(b,t) for t in range(l-2))
                assert moments(a,l-2)-moments(b,l-2)==z*(-1)**(l-2)*factorial(l-2)
                count+=1
    print(count,'finite difference horizons verified exactly.')
    for h,k in [(1,2),(1,3),(2,2),(2,3),(3,3)]:
        for rev in [False,True]:
            a,b,l,z=split(h*h,k*k,rev)
            eps=1/128 if (h,k) in [(1,2),(1,3),(2,2)] else 1/(10*k*2**l)
            physical(h,a,eps,rev)
            physical(k,b,eps,rev)
    print('40 strictly positive Choi matrices checked with both normalizations on each sum.')
    for d,e in [(1,4),(4,4),(2,5),(1,9)]:
        for rev in [False,True]:full(d,e,rev)
    C=[]
    for s in [-1,1]:
        T=np.zeros((4,4),int)
        T[0,0]=1
        T[3,1]=s
        C.append(T)
    for i,j in product(range(2),repeat=2):
        assert np.array_equal(C[i]@C[j],np.diag([1,0,0,0]))
        assert np.trace(C[i].T@C[j])==(2 if i==j else 0)
    print('Nilpotent alternative: all sign pairs depolarize a reused qubit, endpoint score detects correlation.')
