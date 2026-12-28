"""R347. One-step rank plateau and prediction for arbitrary unitary scattering.

Run python -B predict.py with NumPy. A letter (output y, input x) has
label y*s+x. Histories are chronological tuples. A laboratory returns only
equal-length Gram submatrices G[p,q]=Tr(rho L_p^* L_q). All operations on
the hidden Hilbert space are restricted to the laboratory and final audit.
The test requires positive definite rho. No given reference word or
repeatable conditional preparation is used.
"""
import os
for var in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[var]='1'
import numpy as np

if not __debug__:
    raise RuntimeError('Assertions required.')
rng=np.random.default_rng(347311)
RANK_TOL=1e-11
TOL=1e-7

def adj(X):
    return X.conj().T

def check(X,Y):
    assert np.max(np.abs(np.subtract(X,Y)))<TOL

def unitary(d):
    return np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]

def initial(weights):
    assert min(weights)>0
    w=np.array(weights)/sum(weights)
    return unitary(len(w))*np.sqrt(w)

def blocks(s,U):
    d=len(U)//s
    check(adj(U)@U,np.eye(s*d))
    return [U[y*d:(y+1)*d,x*d:(x+1)*d] for y in range(s) for x in range(s)]

def lab(A,C):
    # C is a factor of the state, rho=C C*. There is no eigenbasis input to learn.
    cache={():C}
    def amplitude(w):
        if w not in cache:
            cache[w]=A[w[-1]]@amplitude(w[:-1])
        return cache[w]
    def cols(words):
        return np.column_stack([amplitude(w).ravel() for w in words])
    def query(left,right):
        assert len({len(w) for w in left+right})==1
        return adj(cols(left))@cols(right)
    return query

def rank(M,tol=RANK_TOL):
    return int(sum(np.linalg.svd(M,compute_uv=False)>tol))

def choose(V,h):
    # Pivot on columns with the largest remaining squared lengths. Fix ties.
    residual=V.copy()
    labels=[]
    for _ in range(h):
        norms=np.sum(np.abs(residual)**2,axis=0)
        j=int(np.argmax(norms))
        assert j not in labels and norms[j]>1e-18
        v=residual[:,j]/np.sqrt(norms[j])
        residual-=np.outer(v,v.conj()@residual)
        labels.append(j)
    return labels

def plateau(s,query):
    P=[()]
    sizes=[1]
    while True:
        # Extend a basis instead of materializing every history. For full
        # rank rho independence of weighted columns equals operator independence.
        words=[w+(a,) for w in P for a in range(s*s)]
        assert len(words)<=128, 'fixture too large for this audit'
        G=query(words,words)
        eig,V=np.linalg.eigh(G)
        assert eig[0]>-RANK_TOL
        keep=eig>RANK_TOL
        h=int(sum(keep))
        sizes.append(h)
        assert h>=len(P)
        if h==len(P):
            return P,sizes
        basis=choose(np.sqrt(eig[keep,None])*adj(V[:,keep]),h)
        P=[words[j] for j in basis]

def learn(s,query):
    """Find the first plateau, then use only length n, 2n and 2n+1 tables."""
    P,sizes=plateau(s,query)
    h=len(P)
    base=query(P,P).reshape(-1)
    words=[p+v for p in P for v in P]
    # Rows (p,q), columns (v,w). Each column is O(L_v^* L_w).
    table=query(words,words).reshape(h,h,h,h).transpose(0,2,1,3).reshape(h*h,h*h)
    assert rank(table)==h
    pivots=choose(table,h)
    M=table[:,pivots]
    left=np.linalg.pinv(M,rcond=RANK_TOL)
    check(left@M,np.eye(h))
    # Coordinates in the selected suffix-effect basis.
    one=left@base
    final=base[pivots]
    check(M@one,base)
    check(final@one,1.)
    letters=s*s
    T=np.empty((letters,letters,h,h),dtype=complex)
    for i,j in enumerate(pivots):
        v,w=P[j//h],P[j%h]
        for a in range(letters):
            rows=[p+(a,)+v for p in P]
            for b in range(letters):
                cols=[q+(b,)+w for q in P]
                # O(A_a^* L_v^* L_w A_b) with the inserted pair in the middle.
                col=query(rows,cols).reshape(-1)
                T[a,b,:,i]=left@col
                check(M@T[a,b,:,i],col)
    for x in range(s):
        for y in range(s):
            check(sum(T[s*z+x,s*z+y]@one for z in range(s)),one*(x==y))
    return sizes,one,final,T

def predict_pair(model,p,q):
    sizes,one,final,T=model
    v=one
    assert len(p)==len(q)
    for a,b in reversed(list(zip(p,q))):
        v=T[a,b]@v
    return final@v

def observer_predict(s,model,controls):
    # Propagate the bra and ket of a signal with a two-state observer memory.
    # No exponential summation over the possible histories.
    _,one,final,T=model
    h=len(one)
    M=T.reshape(s,s,s,s,h,h)
    a=np.zeros((2*s,2*s,h),complex)
    a[0,0]=final
    for R in controls:
        b=np.einsum('ij,jkl,mk->iml',R.conj(),a,R).reshape(s,2,s,2,h)
        a=np.einsum('xiyjk,uxvykl->uivjl',b,M).reshape(2*s,2*s,h)
    return (a@one).T

def observer_actual(s,U,C,controls):
    # Direct evolution of system, observer and memory plus purification.
    d=len(C)
    v=np.zeros((s,2,d,d),complex)
    v[0,0]=C
    for R in controls:
        v=(R@v.reshape(2*s,-1)).reshape(s,2,d,d)
        v=np.einsum('yaib,ijbc->yjac',U.reshape(s,d,s,d),v)
    V=v.reshape(2*s,-1)
    check(np.vdot(V,V),1.)
    return V@adj(V)

def audit(name,s,U,C):
    A=blocks(s,U)
    rho=C@adj(C)
    check(np.trace(rho),1.)
    assert np.min(np.linalg.eigvalsh(rho))>RANK_TOL
    # None of these individual nonzero laboratory letters restores rho.
    for a in A:
        out=a@rho@adj(a)
        prob=np.trace(out).real
        if prob>RANK_TOL:
            assert np.linalg.norm(out/prob-rho)>1e-6
    actual=lab(A,C)
    widths=[]
    lengths=[]
    def observe(l,r):
        widths.append(max(len(l),len(r)))
        lengths.append(len(l[0]))
        return actual(l,r)
    model=learn(s,observe)
    sizes,one,final,T=model
    n=len(sizes)-2
    assert max(lengths)==2*n+1
    count=0
    for depth in (2*n+2,2*n+4,2*n+7):
        # A fresh submatrix at a longer horizon. The full Gram can be huge.
        words=[tuple(row) for row in rng.integers(0,s*s,size=(12,depth))]
        measured=actual(words,words)
        inferred=np.array([[predict_pair(model,p,q) for q in words] for p in words])
        check(measured,inferred)
        count+=measured.size
    for depth in (2*n+2,2*n+7,2*n+19,2*n+37):
        controls=[unitary(2*s) for _ in range(depth)]
        fitted=observer_predict(s,model,controls)
        real=observer_actual(s,U,C,controls)
        check(fitted,real)
        check(np.trace(fitted),1.)
    print("%s: s=%d d=%d ranks=%s last training length=%d largest side=%d" %
          (name,s,len(C),','.join(map(str,sizes)),max(lengths),max(widths)))
    return count

def swap_classes():
    # A cyclic change of a two-sector label, with different scattering
    # inside the sectors. The state can have coherence between the sectors.
    V=[unitary(4),unitary(4)]
    U=np.zeros((2,2,2,2,2,2),complex)
    for j in range(2):
        U[:,1-j,:,:,j,:]=V[j].reshape(2,2,2,2)
    return U.reshape(8,8)

def conveyor(size=3):
    # Shift a periodic pointer. Its last emission is XH and all earlier ones are H.
    eye=np.eye(size)
    H=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
    X=np.array([[0.,1.],[1.,0.]])
    return sum(np.kron(R,np.outer(eye[(j+1)%size],eye[j])) for j,R in enumerate([H]*(size-1)+[X@H]))

def tolerance_control():
    # This is a false EARLY stop under thresholding. The two competing
    # devices agree to O(eps) at lengths 1 and 2 but separate at length 3.
    eps=1e-6
    H=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
    rho=np.diag(np.sqrt([1-2*eps,eps,eps]))
    actual=lab(blocks(2,conveyor()),rho)
    constant=lab(blocks(2,H),np.ones((1,1)))
    words=[()]
    for expected_rank in (2,3):
        words=[p+(i,) for p in words for i in range(4)]
        G=actual(words,words)
        assert rank(G,1e-4)==1
        assert rank(G)==expected_rank
        assert np.max(np.abs(G-constant(words,words)))<3*eps
    # Supplying |0>, |0>, |+> gives output-one probability 1-2 eps
    # at step 3 for the conveyor and zero for the constant device.
    # Refresh the signal by summing over both previous outputs.
    def output(query):
        paths=[(2*i,2*j,2+k) for i in range(2) for j in range(2) for k in range(2)]
        G=query(paths,paths)
        return sum(G[i:i+2,i:i+2].sum() for i in range(0,8,2))/2
    check(output(actual),1-2*eps)
    check(output(constant),0.)
    print("At minimum weight 1e-6 a 1e-4 rank threshold sees 1,1,1 instead of 1,2,3.")
    print("Early Gram entries differ from a constant device by less than 3e-6.")
    print("Third-call output-one probabilities 0.999998 and 0. Exact plateau timing matters.")

if __name__=="__main__":
    print("Seed 347311. Rank threshold 1e-11. Absolute comparison tolerance 1e-7.")
    fixtures=[
        ('Binary',2,unitary(4),initial([.6,.4])),
        ('Ternary',3,unitary(6),initial([.7,.3])),
        ('Hidden qutrit',2,unitary(6),initial([.45,.35,.2])),
        ('Two sectors',2,swap_classes(),initial([.4,.3,.2,.1])),
        ('Full dimension four',2,unitary(8),initial([.4,.3,.2,.1])),
        ('Five positions',2,conveyor(5),initial([5,4,3,2,1])),
        ('Nearly pure qubit',2,unitary(4),initial([.999999,.000001])),
        ('Nearly singular',2,conveyor(),np.diag(np.sqrt([.999998,.000001,.000001]))),
        ('Product',2,np.kron(unitary(2),unitary(2)),initial([.73,.27]))]
    count=sum(audit(*f) for f in fixtures)
    print(count,"held-out Gram entries and",4*len(fixtures),"coherent observer states matched.")
    print("Longest test uses 37 more calls than twice the first plateau index.")
    tolerance_control()
