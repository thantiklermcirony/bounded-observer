"""R347. Infer block sizes and design both record filters from ideal Gram data.

Run python -B identify.py with Python 3.11 and NumPy. Only the synthetic
laboratory and the choice of recording length know the clock matrices.
The inference routine gets record overlaps, never B, W, rho or a block basis.
The ordered products use bit zero for the earliest slot.
"""
import os
for variable in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[variable]='1'
from math import isqrt
import numpy as np

if not __debug__:
    raise RuntimeError('Assertions required.')
TOL=1.e-8
rng=np.random.default_rng(347019)

def adj(a):
    return a.conj().T

def check(x,y):
    assert np.max(np.abs(x-y)) < TOL

def unitary(x):
    check(adj(x)@x,np.eye(len(x)))

def rank(a):
    return int(np.count_nonzero(np.linalg.svd(a,compute_uv=False)>TOL))

def columns(mats):
    return np.column_stack([a.ravel() for a in mats])

def ordered(gens,n):
    words=[np.eye(n,dtype=complex)]
    for g in gens:
        words=words+[g@w for w in words]
    return words

def length(B,W):
    """First full chronological span, certified by one plateau."""
    d=len(B)
    words=[np.eye(d,dtype=complex)]
    g=W
    sizes=[1]
    for m in range(d*d):
        if m>7:
            raise RuntimeError('Use a short fixture for the full record tensor.')
        extra=[g@w for w in words]
        n=rank(columns(words+extra))
        if n==sizes[-1]:
            check(rank(columns(words+[adj(B)@w@B for w in words])),n)
            return m,n
        sizes.append(n)
        words+=extra
        g=adj(B)@g@B
    raise AssertionError('No plateau')

def generate(B,W,rho,pref,m):
    """Fresh |+> inputs and a private uniform mixture of 0..pref-1 idle times."""
    d=len(B)
    unitary(B)
    unitary(W)
    state=np.zeros_like(B,dtype=complex)
    for _ in range(pref):
        state+=rho/pref
        rho=B@rho@adj(B)
    vals,u=np.linalg.eigh(state)
    assert min(vals)>-TOL
    check(sum(vals),1.)
    # A purification. Remove zero eigenvalues before taking square roots.
    keep=vals>TOL
    root=u[:,keep]*np.sqrt(vals[keep])
    check(root@adj(root),state)
    lab=[root]
    for _ in range(2*m):
        lab=[B@v for v in lab]+[(B@W)@v for v in lab]
    n=2**m
    # Each entry is a hidden amplitude with one row per output history.
    # lab index x+n*y. First axis x, second axis y, last axis hidden and purifying labels.
    amplitude=np.stack(lab).reshape(n,n,-1).transpose(1,0,2)/n
    check(np.vdot(amplitude,amplitude),1.)
    return amplitude

def observations(amplitude,m):
    """The Gram convention here is the transpose of the record density matrix.
    Only the idle and single-kick overlaps in the second block are used.
    Remove the known common path weight 2^(-2m).
    """
    n=2**m
    return [n*n*(amplitude[:,0,:].conj()@amplitude[:,j,:].T)
            for j in [0]+[2**t for t in range(m)]]

def left_actions(data):
    G=data[0]
    eig,base=np.linalg.eigh(G)
    assert eig.min()>-TOL
    good=eig>TOL
    V=np.sqrt(eig[good,None])*adj(base[:,good])
    check(adj(V)@V,G)
    inv=np.linalg.pinv(V,rcond=TOL)
    gens=[]
    for overlap in data[1:]:
        L=adj(inv)@overlap@inv
        check(adj(V)@L@V,overlap)
        unitary(L)
        gens.append(L)
    return V,gens

def generic(basis):
    z=rng.normal(size=len(basis))+1j*rng.normal(size=len(basis))
    return sum(t*a for t,a in zip(z,basis))

def split(A):
    """Separate spectral clusters of a generic Hermitian matrix."""
    s,U=np.linalg.eigh(A+adj(A))
    return np.split(U,np.flatnonzero(np.diff(s)>TOL)+1,axis=1)

def structure(gens,n):
    """Compute the left algebra, its center and the simple components."""
    words=ordered(gens,n)
    mat=columns(words)
    u,s,_=np.linalg.svd(mat,full_matrices=False)
    basis=[v.reshape(n,n) for v in u[:,s>TOL].T]
    # Solve for elements of the span commuting with every generator.
    commutators=np.vstack([columns([a@g-g@a for a in basis])
                           for g in gens+[np.eye(n)]])
    _,sv,vh=np.linalg.svd(commutators,full_matrices=False)
    center=[sum(t*a for t,a in zip(vec,basis)) for vec in adj(vh)[:,sv<TOL].T]
    blocks=split(generic(center))
    assert len(blocks)==len(center)
    # Build the filter basis from known word coefficients. This avoids
    # making the success rate depend on a degenerate SVD gauge.
    H=generic(words)
    pieces=[]
    for U in blocks:
        P=U@adj(U)
        for g in gens:
            check(P@g,g@P)
        size=rank(columns([adj(U)@g@U for g in basis]))
        q=isqrt(size)
        assert q*q==size and U.shape[1]%q==0
        # Within a simple block a generic Hermitian has q distinct eigenvalues.
        eigenspaces=split(adj(U)@H@U)
        assert len(eigenspaces)==q
        assert all(E.shape[1]*q==U.shape[1] for E in eigenspaces)
        pieces.append([(U@E)@adj(U@E) for E in eigenspaces])
    assert sum(len(ps)**2 for ps in pieces)==len(basis)
    return pieces,mat,words

def infer(data):
    """Gram data alone give the left representation and simultaneous filters.

    Write v for the coordinate of the empty word, and V for all first words.
    On each central block pick a minimal projection p with p v nonzero.
    Partial isometries T_i satisfy T_i^* T_j = delta_ij p in that block.
    Synthesize T_i v in the first block of records, T_i^* in the second.
    This also works when the initial state has deficient rank.
    """
    V,gens=left_actions(data)
    v=V[:,0]
    blocks,mat,words=structure(gens,len(v))
    F1,F2=[],[]
    labels=[]
    vectors=[]
    T=[]
    Z=generic(words)
    inv1=np.linalg.pinv(V,rcond=TOL)
    inv2=np.linalg.pinv(mat,rcond=TOL)
    for k,ps in enumerate(blocks):
        scores=[np.linalg.norm(g@v) for g in ps]
        p=next(g for g,a in zip(ps,scores) if a>=max(scores)-TOL)
        assert np.linalg.norm(p@v)>TOL
        for h in ps:
            part=h@Z@p
            factor=np.linalg.norm(part)/np.sqrt(rank(p))
            assert factor>TOL
            t=part/factor
            check(adj(t)@t,p)
            check(t@adj(t),h)
            a=inv1@(t@v)
            b=inv2@adj(t).ravel()
            check(V@a,t@v)
            check(mat@b,adj(t).ravel())
            F1.append(a)
            F2.append(b)
            labels.append(k)
            vectors.append(p@v)
            T.append(t)
    for i,t in enumerate(T):
        for j,s in enumerate(T):
            check(adj(t)@s,adj(t)@t if i==j else 0.)
    # One scale per filter, shared by all central sectors and outcomes.
    F1,F2=np.array(F1),np.array(F2)
    scale1,scale2=1/np.linalg.norm(F1,2),1/np.linalg.norm(F2,2)
    F1*=scale1
    F2*=scale2
    check(np.linalg.norm(F1,2),1.)
    check(np.linalg.norm(F2,2),1.)
    # Full conditional amplitude Gram, including phase cancellations.
    # Field vectors for unequal output labels are zero.
    N=len(labels)
    ideal=np.zeros((N,N,len(v)),dtype=complex)
    for i in range(N):
        ideal[i,i]=vectors[i]*scale1*scale2/V.shape[1]
    ref=ideal.reshape(N*N,-1)
    return labels,len(v),F1,F2,ref@adj(ref)

def audit(amplitude,m):
    labels,r,F1,F2,expected=infer(observations(amplitude,m))
    # This check uses the full physical amplitude tensor, including all
    # second-block strings not passed to the reconstruction procedure.
    N=len(labels)
    out=np.einsum('ax,by,xyc->abc',F1,F2,amplitude,optimize=True).reshape(N*N,-1)
    state=out@adj(out)
    check(state,expected)
    table=state.diagonal().real.reshape(N,N)
    success=table.sum()
    assert TOL<success<=1+TOL
    assert table.diagonal().min()>TOL
    check(table,np.diag(table.diagonal()))
    check(sum(table.diagonal()/table.sum(axis=1)),N)
    sizes=[]
    bell=np.zeros_like(state)
    for k in sorted(set(labels)):
        indices=np.flatnonzero(np.array(labels)==k)
        q=len(indices)
        sizes.append(q)
        psi=np.zeros((N,N))
        psi[indices,indices]=1/np.sqrt(q)
        assert rank(psi)==q
        weight=sum(table[i,i] for i in indices)
        assert weight>TOL
        bell+=weight*np.outer(psi.ravel(),psi.ravel())
    check(state/success,bell/success)
    # Synthetic readout control. Replace the second successful label by
    # a uniform label with probability 0.03. No change to the failure flag.
    noisy=.97*table+.03*table.sum(axis=1)[:,None]/N
    bound=sum(noisy.diagonal()/noisy.sum(axis=1))
    check(bound,N-.03*(N-1))
    assert N-1<bound<=N+TOL
    return sorted(sizes),r,success,bound

def block(*xs):
    n=sum(len(x) for x in xs)
    out=np.zeros((n,n),complex)
    j=0
    for x in xs:
        out[j:j+len(x),j:j+len(x)]=x
        j+=len(x)
    return out

def pure(ket):
    ket=np.array(ket,dtype=complex)
    return np.outer(ket,ket.conj())/np.vdot(ket,ket)

def shift(n):
    return np.roll(np.eye(n),1,axis=0)

def fixtures():
    H=np.array([[1,1],[1,-1]])/np.sqrt(2)
    Z=np.diag([1.,-1.])
    V=shift(3)
    z3=np.exp(2j*np.pi/3)
    R=np.diag([1,z3,z3**2])
    F=np.array([[z3**(i*j) for j in range(3)] for i in range(3)])/np.sqrt(3)
    # name, B, W, rho, number of mixed idle-prefix lengths, reachable block sizes
    yield 'scalar',V,1j*np.eye(3),pure([1,0,0]),1,[1]
    yield 'phase-cycle',V,R,pure([1,0,0]),3,[1,1,1]
    yield 'classical-hidden',np.kron(V,H),np.kron(R,np.eye(2)),np.eye(6)/6,1,[1,1,1]
    yield 'qubit-pure',H,Z,pure([1,1j]),1,[2]
    yield 'qubit-mixed',H,Z,np.eye(2)/2,1,[2]
    yield 'hidden-factor',np.kron(H,V),np.kron(Z,np.eye(3)),pure([1,0,0,0,1,0]),1,[2]
    yield 'scalar+qubit',block(np.eye(1),H),block(1j*np.eye(1),Z),pure([1,1,0]),1,[1,2]
    yield 'qubit-cycle',np.kron(shift(2),H),block(Z,1j*Z),pure([1,0,0,0]),2,[2,2]
    yield 'two-sectors',block(H,H),block(Z,1j*Z),np.eye(4)/4,1,[2,2]
    yield 'qutrit',F,R,pure([0,1,0]),1,[3]
    yield 'qutrit+scalar',block(F,np.eye(1)),block(R,-np.eye(1)),np.eye(4)/4,1,[1,3]
    yield 'unreached',block(H,F),block(Z,R),pure([1,0,0,0,0]),1,[2]

if __name__=='__main__':
    print('Ideal Gram data. Synthetic clocks. Seed 347019. Tolerance 1e-8.')
    print('d hidden dimension, p idle choices 0..p-1, m slots per block.')
    print('g first-word Gram rank. q simple sizes. Q largest q. N sum q.')
    print('Success is joint filter success per attempted run, before conditioning.')
    print('Noisy is the dimension lower bound with 3% uniform second-label replacement.')
    print('%-17s d p m  g  q      Q N  success     noisy'%('fixture',))
    for name,B,W,rho,pref,expected in fixtures():
        d=len(B)
        V,_=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
        B,W,rho=[V@a@adj(V) for a in (B,W,rho)]
        m,n=length(B,W)
        assert n>=sum(q*q for q in expected)
        amplitude=generate(B,W,rho,pref,m)
        sizes,r,success,noisy=audit(amplitude,m)
        assert sizes==expected,(name,sizes,expected)
        print('%-17s %d %d %d %2d  %-6s %d %d  %.8f  %.3f'%(
            name,d,pref,m,r,'+'.join(map(str,sizes)),max(sizes),sum(sizes),success,noisy))
        if pref>1:
            # Before mixing idle lengths, only one simple block is occupied.
            solo=audit(generate(B,W,rho,1,m),m)
            assert solo[0]==[expected[0]]
    print('All simultaneous-filter output density matrices match flagged Bell mixtures.')
    print('Without prefix mixing, the two cycle examples expose only one occupied block.')
