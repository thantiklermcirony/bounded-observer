"""R347. Exact-length spans for repeated general unitary scattering.
Python 3.11, NumPy. The signal is the first tensor factor. U[y,x] is a
hidden matrix, with y output and x input. No initial state is assumed.
This tests the full operator spans, separately from state-dependent Grams.
"""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
from itertools import combinations,product
from math import gcd
import numpy as np

if not __debug__:
    raise RuntimeError('Assertions required.')
EPS=1.e-8
rng=np.random.default_rng(347092)

def adj(x):
    return x.conj().T

def check(x,y):
    assert np.max(np.abs(np.subtract(x,y)))<EPS

def unitary(u):
    check(adj(u)@u,np.eye(len(u)))
    check(u@adj(u),np.eye(len(u)))

def haar(d):
    g=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    q,r=np.linalg.qr(g)
    return q*(r.diagonal()/abs(r.diagonal()))

def shift(d):
    return np.roll(np.eye(d),1,axis=0)

def cols(basis):
    return np.array(basis).reshape(len(basis),-1).T

def mats(v,d):
    return v.T.reshape(-1,d,d)

def orth(basis):
    """Rank-revealing factorization. Do not enumerate long histories."""
    d=basis.shape[-1]
    X=cols(basis)
    # Reduce very wide products before taking an SVD.
    if X.shape[1]>3*X.shape[0]:
        X=adj(np.linalg.qr(adj(X),mode='r'))
    u,s,_=np.linalg.svd(X,full_matrices=False)
    return mats(u[:,s>EPS],d)

def projection(basis):
    v=cols(basis)
    return v@adj(v)

def same(A,B):
    assert len(A)==len(B)
    check(projection(A),projection(B))

def times(A,B):
    # Cartesian products of two bases followed by orthonormalization.
    return orth((A[:,None]@B[None,:]).reshape(-1,A.shape[1],B.shape[2]))

def star(A):
    return A.conj().transpose(0,2,1)

def nullspace(M,d):
    # Here each constraint matrix has at least d^2 rows.
    assert M.shape[0]>=M.shape[1]==d*d
    _,s,vh=np.linalg.svd(M,full_matrices=False)
    return mats(adj(vh)[:,s<=EPS],d)

def commutant(A,d):
    return nullspace(np.vstack([np.kron(np.eye(d),a.T)-np.kron(a,np.eye(d))
                                for a in A]),d)

def products(U,s,extra=4):
    """Stop at first equality, then continue another four lengths."""
    d=len(U)//s
    letters=U.reshape(s,d,s,d).transpose(0,2,1,3).reshape(s*s,d,d)
    check(sum(adj(a)@a for a in letters),s*np.eye(d))
    check(sum(a@adj(a) for a in letters),s*np.eye(d))
    A=orth(letters)
    words=[np.eye(d,dtype=complex)[None,:,:]/np.sqrt(d)]
    m=None
    for n in range(d*d+extra):
        nxt=times(A,words[-1])
        same(nxt,times(words[-1],A))
        assert len(nxt)>=len(words[-1])
        if len(nxt)==len(words[-1]) and m is None:m=n
        if m is not None:
            assert len(nxt)==len(words[m])
            same(times(star(A),nxt),words[-1])
            same(times(nxt,star(A)),words[-1])
        words.append(nxt)
        if m is not None and n>=m+extra-1:break
    assert m is not None and len(words)==m+1+extra
    return m,words,letters

def noiseless(U,s):
    """Independent calculation from exact no-leakage constraints.
    N_0=M_d. X belongs to N_(j+1) iff U (I x X) U* = I x Y, Y in N_j.
    """
    d=len(U)//s
    eye=np.eye(d*d,dtype=complex)
    N=mats(eye,d)
    images=[U@np.kron(np.eye(s),x)@adj(U) for x in N]
    reduced=[t.reshape(s,d,s,d).trace(axis1=0,axis2=2)/s for t in images]
    loss=cols([t-np.kron(np.eye(s),y) for t,y in zip(images,reduced)])
    T=cols(reduced)
    for _ in range(d*d):
        next_N=nullspace(np.vstack([loss,(eye-projection(N))@T]),d)
        if len(next_N)==len(N):
            same(next_N,N)
            break
        assert len(next_N)<len(N)
        N=next_N
    else:raise AssertionError('No stabilization')
    Y=mats(T@cols(N),d)
    same(Y,N)
    same(star(N),N)
    same(times(N,N),N)
    R=commutant(N,d)
    same(commutant(R,d),N)
    same(times(R,R),R)
    # Build an implementing B from the polar factor of a generic
    # intertwiner. X maps to B X B*, so B X - Y B = 0 on a basis.
    equations=np.vstack([np.kron(np.eye(d),x.T)-np.kron(y,np.eye(d))
                         for x,y in zip(N,Y)])
    space=nullspace(equations,d)
    assert len(space)==len(R)
    coefficients=rng.normal(size=len(space))+1j*rng.normal(size=len(space))
    candidate=sum(c*v for c,v in zip(coefficients,space))
    left,sv,right=np.linalg.svd(candidate)
    assert min(sv)>EPS
    B=left@right
    unitary(B)
    check(B@N@adj(B),Y)
    same(B@R@adj(B),R)
    return N,R,B

def audit(U,s,expected=None):
    unitary(U)
    d=len(U)//s
    m,S,letters=products(U,s)
    N,R,B=noiseless(U,s)
    same(S[1],orth(letters))
    if expected is not None:
        assert (len(N),len(R))==expected
    # For all lengths S_n lies in B^n R. Check both sides independently.
    for n,T in enumerate(S):
        power=np.linalg.matrix_power(B,n)
        P=projection(power@R)
        check(P@cols(T),cols(T))
        if n<m:
            assert len(T)<len(R)
            continue
        same(T,power@R)
        same(T,R@power)
        same(times(star(T),T),R)
        same(times(T,star(T)),R)
        same(times(T,R),T)
        same(times(R,T),T)
    for k in range(1,5):
        same(times(S[m],S[k]),S[m+k])
        same(times(star(S[k]),S[m+k]),S[m])
        same(times(S[m+k],star(S[k])),S[m])
    return m,[len(x) for x in S[:m+2]],len(N),len(R)

def swap(d):
    return np.eye(d*d).reshape(d,d,d,d).transpose(1,0,2,3).reshape(d*d,d*d)

def cyclic():
    # Hidden sector x active qubit x spectator qubit.
    # The two sectors are permuted. The active qubit scatters in each.
    s=2
    U=np.zeros((s,2,4,s,2,4),complex)
    for c in range(2):
        U[:,1-c,:,:,c,:]=np.kron(haar(4),haar(2)).reshape(s,4,s,4)
    return U.reshape(16,16)

def skew():
    """A one-letter span containing no invertible operator.
    Use a parity configuration of the type in Cabello, Estebaranz and
    Garcia-Alcaine, Phys. Lett. A 212 (1996), arXiv:quant-ph/9706009.
    Index nine bases in the lexicographic enumeration below. Their
    orthogonality and incidence are checked independently using integers.
    """
    rays=[v for v in product((-1,0,1),repeat=4)
          if sum(t*t for t in v) in (1,2,4) and next(t for t in v if t)==1]
    bases=[b for b in combinations(range(len(rays)),4)
           if all(sum(u*v for u,v in zip(rays[j],rays[k]))==0
                  for j,k in combinations(b,2))]
    chosen=[bases[j] for j in [1,2,6,7,8,13,17,19,20]]
    # Each hidden vertex carries an orthogonal basis of four rays.
    # Join the two vertices sharing a ray by its projector and the
    # negative reverse projector. All entries are exact multiples of 1/4.
    U=np.zeros((4,9,4,9),dtype=int)
    hits=0
    for j,v in enumerate(rays):
        pair=[a for a,c in enumerate(chosen) if j in c]
        if not pair:continue
        assert len(pair)==2
        a,b=pair
        assert not np.any(U[:,a,:,b])
        P=np.outer(v,v)*(4//int(np.dot(v,v)))
        U[:,a,:,b]=P
        U[:,b,:,a]=-P
        hits+=1
    assert hits==18
    assert np.array_equal(U,-U.transpose(0,3,2,1))
    mat=U.reshape(36,36)
    assert np.array_equal(mat@mat.T,16*np.eye(36,dtype=int))
    # Every signal block and every linear combination is skew-symmetric
    # of odd order, so the determinant vanishes identically.
    return mat/4

def late(d,k):
    """Shift and one rank-one reflection. Hidden labels run modulo d."""
    assert 0<k<d and gcd(d,k)==1
    B=adj(shift(d))
    v=np.eye(d)[0]+.5*np.eye(d)[k]
    W=np.eye(d)-2*np.outer(v,v)/np.vdot(v,v)
    return np.block([[B,np.zeros_like(B)],[np.zeros_like(B),B@W]])

def exact_late(d,k):
    """Exact comparison by paths. No matrix rank threshold.
    After stripping B^n take the span of chronological products of the
    projections onto v_j=e_j+e_(j+k)/2 and identity. A nonempty product
    is a matrix unit |v_b><v_a| up to a nonzero factor iff each consecutive
    label differs by 0 or +/-k. The v_j are a basis. The identity has
    nonzero coefficients everywhere because the inverse Gram circulant
    has entries proportional to (-1/2)^u+(-1/2)^(d-u) at lag u*k mod d.
    Thus dimension = min(d^2, number of reachable ordered pairs + 1).
    """
    assert 0<k<d and gcd(d,k)==1
    assert all((-1)**u*2**(d-u)+(-1)**(d-u)*2**u!=0 for u in range(d))
    reached=[set() for _ in range(d)]
    # D[a,b] records the earliest last slot for an ordered pair.
    D={}
    n=0
    sizes=[1]
    while sizes[-1]<d*d:
        j=n%d
        reached[j]|={j}|reached[(j-k)%d]|reached[(j+k)%d]
        for a in reached[j]:D.setdefault((a,j),n)
        sizes.append(min(d*d,len(D)+1))
        assert sizes[-1]>sizes[-2]
        n+=1
    assert n==d-1+k*(d-k)
    for a in range(d):
        for t in range(d):
            j=(a+t*k)%d
            earliest=a+min(t*k,(d-t)*(d-k))
            assert D.get((a,j))==(earliest if earliest<n else None)
    return sizes+[d*d]

def example(name,s,U,expected=None,late_index=None):
    m,sizes,p,q=audit(U,s,expected)
    d=len(U)//s
    if late_index is not None:assert sizes==exact_late(d,late_index)
    print('%-16s %d %d %2d %2d %2d '%(name,s,d,p,q,m)+','.join(map(str,sizes)))

if __name__=='__main__':
    print('Synthetic unitary scattering. Seed 347092. Absolute threshold 1e-8.')
    print('name             s d  N  R  m ranks h_0 through h_(m+1)')
    print('N and R denote dimensions of the stable noiseless algebra and its commutant.')
    example('product',2,np.kron(haar(2),haar(3)),(9,1))
    example('swap',3,swap(3),(1,9))
    example('swap-delayed',2,np.kron(swap(2),np.eye(2))@np.kron(np.eye(2),swap(2)),(1,16))
    example('spectator',2,np.kron(haar(4),haar(3)),(9,4))
    example('cycle+spectator',2,cyclic(),(8,8))
    example('generic',3,haar(15),(1,25))
    example('skew-odd',4,skew(),(1,81))
    for d in (5,7,9):
        k=d//2
        example('late-k=%d'%k,2,late(d,k),(1,d*d),k)
    for typ in ('permutation','complex'):
        records=[]
        for s,d in ((2,2),(2,3),(2,4),(2,5),(3,3),(3,4)):
            for _ in range(8):
                if typ=='permutation':
                    U=np.eye(s*d)[rng.permutation(s*d)]
                else:
                    U=haar(s*d)
                m,_,p,q=audit(U,s)
                records.append((m,p,q))
        print('%d %s cases, largest m=%d, %d with non-scalar N.'%(
            len(records),typ,max(r[0] for r in records),sum(r[1]>1 for r in records)))
    cases=[(d,k) for d in range(2,32) for k in range(1,d) if gcd(d,k)==1]
    for d,k in cases:exact_late(d,k)
    print('Exact reachable-pair calculation for %d coprime (d,k), 2<=d<=31.'%len(cases))
    print('At d=31, k=15, m=%d. Every earlier pair of consecutive ranks differs.'%(len(exact_late(31,15))-2))
    print('Every numerical case checked four lengths past the first plateau, both shift directions and product spans.')
