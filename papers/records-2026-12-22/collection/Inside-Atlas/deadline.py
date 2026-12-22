"""Uncontrolled influence. Blind reverse calculation from a recurrence."""
from math import sqrt
from itertools import permutations
import numpy as np
from tolerance import I,X,Y,Z,kron,hs
from calibrate import adj,unit
if not __debug__: raise RuntimeError('Enable assertions')

def orbit(W,A,r):
    v=[A]
    for _ in range(r):v.append(adj(W,v[-1]))
    return v
def order(A):
    # Numerical rank check for well-separated exact examples only.
    v=np.stack(A).reshape(len(A),-1).T
    r=np.linalg.matrix_rank(v,tol=1e-9)
    assert np.linalg.matrix_rank(v[:,:r],tol=1e-9)==r
    return r

def certificate(g,c):
    # g_j=normalized trace of X^dagger times its jth translate.
    r=len(c)
    G=np.array([[g[j-i] if j>=i else np.conj(g[i-j]) for j in range(r+1)] for i in range(r+1)])
    v=np.r_[-c,1.]
    q=v.conj()@G@v
    assert abs(q.imag)<1e-9 and q.real>-1e-9
    return sqrt(max(0.,q.real))
def forecast(c,a,future,eps):
    # No reverse reading is used to make this prediction.
    m=len(c)-a
    z=future[a]-2*eps-sum(abs(c[i])*future[i-m] for i in range(m,len(c)))
    denom=sum(abs(x) for x in c[:m])
    assert denom>1e-14
    return m,max(0,z/denom)

def examine(W,A,B,degree=None,show=False):
    n=len(A)
    cols=orbit(W,A,degree or n*n)
    r=degree or order(cols)
    v=np.stack(cols[:r+1]).reshape(r+1,-1).T
    g=[np.trace(A.conj().T@C)/n for C in cols[:r+1]]
    if degree is not None:
        # For the five-register forecast, fit ONLY the forward return data.
        G=np.array([[g[j-i] if j>=i else np.conj(g[i-j]) for j in range(r+1)] for i in range(r+1)])
        c=np.linalg.solve(G[:r,:r],G[:r,r])
    else:
        c=np.linalg.lstsq(v[:,:r],v[:,r],rcond=1e-12)[0]
    err=hs((v[:,r]-v[:,:r]@c).reshape(n,n))
    eps=certificate(g,c)
    assert abs(eps-err)<1e-6
    D=[hs(C@B-B@C) for C in cols]
    if not any(d>1e-8 for d in D): return None
    a=next(k for k,d in enumerate(D) if d>1e-8)
    assert 0<a<r
    m,bound=forecast(c,a,D[:a+1],eps)
    rev=[hs(C@A-A@C) for C in orbit(W,B,m)]
    assert max(rev)+2e-8>=bound
    if degree is None or err<1e-9:
        b=next(k for k,d in enumerate(rev) if d>1e-8)
        assert a+b<=r
        if a+b==r:
            assert abs(rev[b]-D[a])<1e-7
    if show:print('r %d  first %d  reverse by %d  residual %.6f  forecast >= %.6f  observed max %.6f'%(r,a,m,eps,bound,max(rev)))
    return bound

def ring():
    # Pauli packet is shifted clockwise. The rank formula is exact since
    # each distinct position is a different orthogonal Pauli string.
    num=0
    for r in range(2,66):
        for a in range(1,r):
            fwd=[2.*(i%r==a) for i in range(r)]
            c=[1]+[0]*(r-1)
            m,low=forecast(c,a,fwd[:a+1],0.)
            first=next(b for b in range(1,r+1) if (b+a)%r==0)
            assert m==first and low==2.
            num+=1
    print(num,'cyclic source and receiver placements attained the time and strength equalities.')
    # An asymmetric finite permutation with local pure input states.
    r=5
    W=np.eye(2**r)[:,[(i>>1)+((i&1)<<(r-1)) for i in range(2**r)]]
    A=kron(X,I,I,I,I)
    B=kron(I,I,Z,I,I)
    examine(W,A,B,5,True)
    for angle in [0.01,.05,.2,.8]:
        H=kron(Z,X,I,X,I)
        noisy=(np.cos(angle)*np.eye(32)-1j*np.sin(angle)*H)@W
        examine(noisy,A,B,5,True)
def examples():
    # All 8! classical permutations acting as a reversible three-qubit
    # pulse. Detect both ways with commuting diagonal signs at the ends
    # or transverse probes, recording the full Pauli-permutation orbit.
    A=kron(X,I,I)
    B=kron(I,I,Z)
    E=np.eye(8)
    num=0
    for perm in permutations(range(8)):
        # Exact integer arrays. Test every noncommuting contact. The
        # actual orbit period may exceed the dimension of its span.
        V=E[:,perm]
        T=A
        vector=[]
        D=[]
        while True:
            vector.append(T.reshape(-1))
            D.append(np.count_nonzero(T@B-B@T))
            T=V@T@V.T
            if np.array_equal(T,A):break
        if sum(D)==0:continue
        a=next(j for j,d in enumerate(D) if d)
        v=B
        for b in range(1,len(D)+1):
            v=V@v@V.T
            e=np.count_nonzero(v@A-A@v)
            if e:break
        assert e
        r=np.linalg.matrix_rank(np.stack(vector),tol=1e-9)
        assert 0<a and a+b<=r
        if a+b==r:assert D[a]==e
        num+=1
    print('40320 reversible three-bit permutations,',num,'with contact. No deadline violations.')
    # Generic unitaries usually allow immediate contact. Use an actual
    # operator return rank from dense Gram data.
    for _ in range(12):
        U=unit(4)
        examine(U,kron(X,I),kron(I,Y))
    print('12 dense two-qubit pulses passed numerical rank and reverse strength checks.')

if __name__=='__main__':
    ring()
    examples()
