"""Orbit.md. Finite controls and quadrature, with no equilibrium simulation."""
from cut import np, I, D, tr, ad, close, expm, b, matrices, polar, symbol
from itertools import combinations, product
rng=np.random.default_rng(56931)
site=[0,1,4,5]
sq=lambda x: np.vdot(x,x).real
def compress(z):
    return symbol(z)[:,site][:,:,site]

def grid(m):
    # K(z)=20-sum_{i!=j} z_i conj(z_j). Use one Fourier moment per ordered pair
    # instead of enumerating m^8 pairs. Verify by direct summation at m=3.
    phase=np.exp(2j*np.pi*np.arange(m)/m)
    sl=np.array(list(product(phase,repeat=3)))
    M=np.zeros((5,5,4,4),complex)
    norm=occ=0.
    for t in phase:
        z=np.ones((len(sl),5),complex)
        z[:,0]=t; z[:,1:4]=sl
        C=compress(z)
        norm+=sq(C); occ+=sum(tr(C)).real
        M+=np.einsum('ai,aj,akl->ijkl',z,z.conj(),C,optimize=True)
    M/=m**4; norm/=m**4; occ/=m**4
    mean=M[0,0]
    delta=norm-sq(mean); gamma=occ-norm
    close(gamma+delta,tr(mean@(I(4)-mean)))
    c0=12*(20*delta+sq(M)-5*sq(mean))
    if m==3:
        z=np.ones((m**4,5),complex)
        z[:,:4]=list(product(phase,repeat=4))
        C=compress(z)
        K=25-abs(z@D(z))**2
        close(c0,6*np.mean(K*np.sum(abs(C[:,None]-C)**2,axis=(-1,-2))))
    assert min(delta,gamma,c0)>0
    print(f'{m:4}    {gamma:.8f}    {delta:.8f}   {c0:.8f}')

def hessian(z):
    # Uncompressed tangent, ordered color pair. Include all five slots.
    u=z-z.mean(axis=-1,keepdims=True)
    K=5*np.sum(abs(u)**2,axis=-1)
    close(K,25-abs(z.sum(axis=-1))**2)
    H=K[...,None,None]*(I(5)-.2)-5*u[...,None]*u.conj()[...,None,:]
    close(tr(H),3*K)
    close(H@H,K[...,None,None]*H)
    return H,K

def phases(q):
    P=np.ones((q,5),complex)
    P[:,:4]=np.exp(2j*np.pi*rng.random((q,4)))
    z=P[:,None]*P.conj()
    C=compress(z.reshape(-1,5)).reshape(q,q,4,4)
    # Exact Haar twirl, including the one-dimensional invariant sector.
    J=C[np.arange(q),np.arange(q)].mean(axis=0)
    T=(C.sum(axis=(0,1))-J)/(q*q-1)
    delta=(sq(C)-sq(J)-(q*q-1)*sq(T))/q**2
    H,K=hessian(z)
    # Sum over the unchanged index first, for both left and right changes.
    cost=np.zeros((q,q))
    for X in (C,C.swapaxes(0,1)):
        Y=X.reshape(q,-1)
        A=(Y@D(Y)).real
        cost+=A.diagonal()[:,None]+A.diagonal()-2*A
    E=np.einsum('ac,acjj->j',cost,H).real/q**3
    close(E.sum(),3*np.sum(cost*K)/q**3)
    assert min(E)>0 and delta>0
    # One Gaussian proxy draw. Each unordered pair has covariance H/q.
    v=rng.normal(size=(q,q,5))+1j*rng.normal(size=(q,q,5))
    W=H@v[...,None]
    G=W[...,0]/np.sqrt(2*q*np.where(K>0,K,1))[...,None]
    G=np.triu(G.transpose(2,0,1),1)
    G=G+D(G)
    observed=np.einsum('ac,jac->j',cost,abs(G)**2)/q**2
    print(f'{q:4}    {delta:.8f}    {min(E):.6f}    {sum(E):.6f}    {sum(observed):.6f}')
    if q==4:
        X=np.einsum('aij,ab->iajb',C.reshape(q*q,4,4),I(q*q)).reshape(4*q*q,-1)
        p=I(q).ravel()
        C0=np.kron(T,I(q*q))+np.kron(J-T,np.outer(p,p)/q)
        close(sq(X-C0)/q**2,delta)
        for j,g in enumerate(G):
            A=np.kron(I(4),ad(g))
            close(sq(X@A-A@X)/q**2,observed[j])
            close(C0@A,A@C0)
            V=expm(1j*g/16)
            S=np.kron(I(4),np.kron(V,V.conj()))
            X1=S@X@D(S)
            close(tr((X-C0)@X1),q*q*delta-.5*sq(X-X1))
        return P,G/np.where(K>0,K,1),G,X

def loops(U,slot):
    # Differentiate -Re tr of each ring. Insert a left generator before a
    # forward letter or just after its inverse, then cycle it to the front.
    for i,j,k in combinations(range(5),3):
        idx=[i,j,k,i,j,k]
        word=[U[a] if n%2==0 else D(U[a]) for n,a in enumerate(idx)]
        for n,a in enumerate(idx):
            if a!=slot: continue
            h=n+n%2
            W=np.linalg.multi_dot(word[h:]+word[:h])
            yield W if n%2==0 else D(W)

def raw(P,Y,G,X):
    # Synthetic transverse displacement Y/scale at fixed q. The six-letter
    # loops give raw score F=scale*grad S, so F -> H Y=G. Use slot zero.
    q=len(P); u=1/16
    def gate(V): return np.kron(I(4),np.kron(V,V.conj()))
    def contrast(C,V):
        R=gate(V)
        return np.linalg.norm(R@C@D(R)-C)/q
    target=expm(1j*u*G[0])
    close(gate(target),np.kron(I(4),expm(1j*u*ad(G[0]))))
    ref=contrast(X,target)
    assert ref>0
    print(f'Raw controls, q={q}, target band distance {ref:.7f}, pulse u={u}')
    print('scale   cycles  score error   word error    band dist    midpoint L=4 dist')
    for scale,cycles in [(1024,q*q),(8192,q*q),(65536,q*q),(65536,256)]:
        U=np.array([expm(1j*y/scale)@np.diag(p) for y,p in zip(Y,P.T)])
        words=list(loops(U,0))
        F=scale*sum((w-D(w))/(2j) for w in words)
        repeat=round(scale*u/cycles)
        close(repeat*cycles,scale*u)
        V=np.linalg.matrix_power(np.linalg.multi_dot(
            [np.linalg.matrix_power(w,repeat) for w in words]),cycles)
        close(D(V)@V,I(q))
        err=np.linalg.norm(F-G[0]); perr=np.linalg.norm(V-expm(1j*u*F))
        # Restrict the actual open midpoint in the relative door frame.
        _,_,T=matrices(U@D(U[4]))
        A=polar((T@T)[:,4*q*q:])
        a=np.concatenate([s*q*q+np.arange(q*q) for s in site])
        R=A[a]@D(A[a])
        v=contrast(R,V)
        assert v>0
        print(f'{scale:5}  {cycles:5}   {err:10.3e}    {perr:10.3e}    {contrast(X,V):.7f}    {v:.7f}')
    assert err<2e-5 and perr<7e-5
    close(contrast(I(4*q*q)/2,V),0.)

if __name__=='__main__':
    zero,roots=compress(np.array([np.ones(5),np.exp(2j*np.pi*np.arange(1,6)/5)]))
    close(zero,I(4)/2)
    hi=np.linalg.eigvalsh(roots[:2,:2])[-1]
    assert hi<1/(5+b)+1e-12
    print(f'Coincidence C=I/2. Fifth roots max upper occupation {hi:.8f} <= {1/(5+b):.8f}')
    print('side    gamma         Delta         score c0')
    for m in (3,6,10,14): grid(m)
    print('Finite phase lists. Conditional expected score contrasts and one Gaussian draw')
    print('   q    Delta_q       min E_j      sum E_j     sample sum')
    small=phases(4)
    for q in (16,64,160): phases(q)
    raw(*small)
    print('Band and midpoint distances use Frobenius / q. Synthetic controls only.')
