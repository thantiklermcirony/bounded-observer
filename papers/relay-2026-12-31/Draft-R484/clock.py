"""R484. Independent finite tests of the alternating cycle and its physical clock."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations
from math import factorial, prod
import numpy as np


def parity(p):
    return (-1)**sum(x > y for i,x in enumerate(p) for y in p[i+1:])


def cycle(p):
    c=(0,)+p
    return tuple(c[(c.index(i)+1)%len(c)] for i in range(len(c)))


def normpoly(k):
    r=2*k-1
    # Simultaneous relabelling lets us fix the first cycle to (0,1,...).
    a=Counter()
    for p in permutations(range(1,r)):
        h=tuple((x-1)%r for x in cycle(p))
        seen=set()
        c=0
        for i in range(r):
            if i in seen:continue
            c+=1
            while i not in seen:
                seen.add(i)
                i=h[i]
        a[c]+=parity(p)
    b=Counter({1:1})
    for j in range(1,k):
        y=Counter()
        for l,v in b.items():
            y[l+2]+=v
            y[l]-=j*j*v
        b=y
    assert a==b
    print('k',k,'squared norm / factorial, increasing odd powers',*[a[i] for i in range(1,r+1,2)])


def poly(d,k):
    return d*prod(d*d-j*j for j in range(1,k))


def threshold(d,k):
    return Q(factorial(2*k-1),(d//k)**(2*k-3)*poly(d,k))


def limit(blocks,k):
    d=sum(n*m for n,m in blocks)
    return sum(Q(poly(m,k),n**(2*k-3)*poly(d,k)) for n,m in blocks)


def profile(d,lo=(1,1)):
    if d==0:
        yield ()
        return
    for n in range(1,d+1):
        for m in range(1,d//n+1):
            if (n,m)>=lo:
                for other in profile(d-n*m,(n,m)):
                    yield ((n,m),)+other


def spectra():
    count=0
    for d in range(2,13):
        best=[None]*(d+1)
        for b in profile(d):
            for k in range(2,d+1):
                h=limit(b,k)
                assert (h>0)==(max(m for n,m in b)>=k)
                if h>0:
                    assert threshold(d,k)<=h<=1
                    best[k]=h if best[k] is None else min(h,best[k])
                count+=1
        assert all(best[k]==threshold(d,k) for k in range(2,d+1))
        if d<=6:print('D',d,'sharp positive limits',*[str(best[k]) for k in range(2,d+1)])
    print(count,'profile and threshold checks passed')


def operator(d,k):
    r=2*k-1
    a=np.eye(d**r).reshape([d]*(2*r))
    z=np.zeros_like(a)
    for p in permutations(range(1,r)):
        c=cycle(p)
        z+=parity(p)*a.transpose(c+tuple(range(r,2*r)))
    assert np.array_equal(z.reshape(d**r,-1).T,((-1)**(k-1))*z.reshape(d**r,-1))
    assert (z*z).sum()==factorial(r-1)*poly(d,k)
    return z


def contract(a,M,allslots):
    # The matrix coordinates are (row,column), flattened in C order.
    r=a.ndim//2
    d=a.shape[0]
    b=a
    for j in range(0 if allslots else 1,r):
        x=np.moveaxis(b,[j,j+r],[0,1])
        b=np.moveaxis((M@x.reshape(d*d,-1)).reshape(x.shape),[0,1],[j,j+r])
    y=np.vdot(a,b)/np.vdot(a,a)
    assert abs(y.imag)<1e-9
    return float(y.real)


def direct(gens,blocks):
    d=len(gens[0])
    steps=[np.eye(d),*gens]
    weights=[.5]+[.5/len(gens)]*len(gens)
    M=sum(w*np.kron(g,g.conj()) for g,w in zip(steps,weights))
    v,B=np.linalg.eigh(M)
    keep=v>1-1e-9
    assert v.min()>-1e-9
    assert keep.sum()==sum(m*m for n,m in blocks)
    P=B[:,keep]@B[:,keep].conj().T
    rho=max(v[~keep],default=0.)
    count=0
    for k in range(2,min(3,d)+1):
        a=operator(d,k)
        h=float(limit(blocks,k))
        for allslots in [False,True]:
            assert abs(contract(a,P,allslots)-h)<1e-9
            last=1.
            for t in [0,1,2,5]:
                x=contract(a,np.linalg.matrix_power(M,t),allslots)
                assert h-1e-9<=x<=min(last,h+(1-h)*rho**t)+1e-9
                if t==1 and k==2 and not allslots:
                    raw=0.
                    for u,w in zip(steps,weights):
                        for v0,w0 in zip(steps,weights):
                            T=u.trace()*(u.conj().T@v0).trace()*v0.trace().conjugate()
                            K=(u@v0.conj().T@u.conj().T@v0).trace()
                            raw+=w*w0*(T-K).real
                    assert abs(x-raw/poly(d,2))<1e-9
                last=x
                count+=1
    return count


def examples():
    I=np.eye(2)
    X=I[::-1]
    Z=np.diag([1,-1])
    T=np.diag([1,1,1,-1])
    V=np.diag([1,1j,-1j])
    return [([I],[(1,2)]),([Z],[(1,1)]*2),([X,Z],[(2,1)]),
            ([V,V.conj().T],[(1,1)]*3),([np.eye(3)],[(1,3)]),
            ([T],[(1,3),(1,1)]),
            ([np.kron(Z,I),np.kron(I,Z)],[(1,1)]*4),
            ([np.kron(Z,I),np.kron(X,I)],[(2,2)])]


def pair_effect(d,M):
    # Normalized HS coordinates. First input is I, additions are I and
    # discards are normalized. Test every matrix unit, bypassing formulas.
    Eye=np.eye(d)
    def parity_sig(x):
        return (x.transpose(1,0,2,3)+x.transpose(0,1,3,2))/2
    def mix(x):
        return np.einsum('acbd,bjdl->ajcl',M.reshape([d]*4),x)
    acc=[]
    for e in np.eye(d*d):
        t=(np.kron(e.reshape(d,d),Eye)).reshape([d]*4)
        f=parity_sig(mix(parity_sig(t)))
        c=parity_sig(mix(f))
        acc.append([np.trace(u,axis1=1,axis2=3).ravel()/d for u in [f,c]])
    return np.array(acc).transpose(1,2,0)


def pair_test(gens,blocks):
    d=len(gens[0])
    M=np.eye(d*d)*.5+sum(np.kron(g,g.conj()) for g in gens)*(.5/len(gens))
    v,B=np.linalg.eigh(M)
    keep=v>1-1e-9
    P=B[:,keep]@B[:,keep].conj().T
    rho=max(v[~keep],default=0.)
    count=0
    for t in [0,1,3,10,None]:
        A=P if t is None else np.linalg.matrix_power(M,t)
        eps=0 if t is None else rho**t
        f,c=pair_effect(d,A)
        for p in range(5):
            for q in range(3):
                x=np.eye(d).ravel()
                y=np.linalg.matrix_power(c,q)@np.linalg.matrix_power(f,p)@x
                actual=x@y/d
                want=sum(n*m*(m/n)**p/n**(2*q) for n,m in blocks)/d**(1+p+q)
                assert abs(actual-want)<=(p+2*q)*eps+1e-9
                count+=1
        x=np.eye(d).ravel()
        paired=((d*d)*(x@f@f@x)-d*(x@c@x))/poly(d,2)
        assert abs(paired-contract(operator(d,2),A,False))<1e-9
    return count


def filter_test():
    def cheb(s,x):
        a,b=1,x
        for _ in range(1,s):a,b=b,2*x*b-a
        return b
    for rho in (Q(1,2),Q(4,5),Q(99,100)):
        b=rho*rho
        p0=[Q(1)]
        p1=[Q(-1),2/b]
        for s in range(1,10):
            m=cheb(s,2/b-1)
            assert sum(p1)==m
            assert sum(map(abs,p1))==cheb(s,2/b+1)
            for i in range(17):
                x=i*b/16
                assert abs(sum(c*x**j for j,c in enumerate(p1)))<=1
            p2=[Q(0)]*(len(p1)+1)
            for j,c in enumerate(p1):
                p2[j]-=2*c
                p2[j+1]+=4*c/b
            for j,c in enumerate(p0):p2[j]-=c
            p0,p1=p1,p2
    print('27 exact horizon filters and coefficient budgets passed')


def slow():
    a=operator(2,2)
    for ang in [.1,.01,.001]:
        c=np.cos(ang)
        rho=(1+c)/2
        M=np.diag([1,rho,rho,1])
        # Pauli epsilon has two non-diagonal and one diagonal slots.
        h=contract(a,np.linalg.matrix_power(M,1000),True)
        assert abs(h-rho**2000)<1e-10
        print('phase',ang,'k=2, all three words of length 1000, normalized return',format(h,'.6f'))
    print('Matched a slowly vanishing signal at fixed word length.')


if __name__=='__main__':
    for j in range(2,6):normpoly(j)
    spectra()
    print(sum(direct(g,b) for g,b in examples()),'direct alternating-cycle propagation checks passed')
    slow()
    filter_test()
    print(sum(pair_test(g,b) for g,b in examples()),'two-carrier moment tests passed')
