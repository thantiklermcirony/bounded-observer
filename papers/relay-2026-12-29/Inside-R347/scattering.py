"""R347. Finite realization from one scattering-history Gram matrix.

Run with Python 3.11 and NumPy.  The learner receives just the signal
dimension and the last positive Gram matrix, with a designated 00 return.
The premise that this herald restores the hidden state is separate.  A
control shows why it cannot be certified from rank stabilization alone.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
from math import sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Assertions required.")
TOL = 1.e-9
rng = np.random.default_rng(347206)

def adj(A):
    return A.conj().T

def check(X, Y):
    assert np.max(np.abs(X-Y)) < TOL

def unitary(U):
    check(U @ adj(U), np.eye(len(U)))
    check(adj(U) @ U, np.eye(len(U)))

def rank(X):
    return int(np.sum(np.linalg.svd(X, compute_uv=False) > TOL))

def random_unitary(d):
    A = rng.normal(size=(d,d)) + 1j*rng.normal(size=(d,d))
    return np.linalg.qr(A)[0]

def root(A):
    v, V = np.linalg.eigh(A)
    assert v.min() >= -TOL
    return (V*np.sqrt(np.maximum(v,0))) @ adj(V)

def joint(s,blocks):
    return np.block([list(blocks[y*s:(y+1)*s]) for y in range(s)])

def split(s,U):
    d = len(U)//s
    assert U.shape == (s*d,s*d)
    return [U[y*d:(y+1)*d,x*d:(x+1)*d] for y in range(s) for x in range(s)]

def columns(vs):
    return np.column_stack([v.ravel() for v in vs])

def step(blocks, vs):
    # One history letter is y*s+x. The earliest letter is least significant.
    return [a @ v for a in blocks for v in vs]

def gram(vs):
    Z = columns(vs)
    return adj(Z) @ Z  # transpose of the unnormalized history Choi matrix

def recover(s, G):
    """Use the plateau matrix only, without a clock, rank or p as input."""
    q = s*s
    h = 0
    while q**h < len(G):
        h += 1
    assert h > 0 and G.shape == (q**h,q**h)
    check(G,adj(G))
    check(np.trace(G),s**h)
    assert G[0,0].real > TOL
    p = float(G[0,0].real)**(1/h)
    assert 0 < p <= 1+TOL
    val, vec = np.linalg.eigh(G)
    assert val.min() >= -TOL
    keep = val > TOL
    V = np.sqrt(val[keep,None])*adj(vec[:,keep])
    check(adj(V) @ V,G)
    # The leading e=00, then an arbitrary length-h-1 history.
    X = V[:,::q]/sqrt(p)
    if rank(X) != V.shape[0]:
        return None
    # In contrast, the last letter is held fixed in each consecutive block.
    right = np.linalg.pinv(X,rcond=TOL)
    Y = np.hsplit(V,q)
    K = [y @ right for y in Y]
    for k,y in zip(K,Y):
        check(k @ X,y)
    unitary(joint(s,K))
    init = V[:,0]/sqrt(p**h)
    check(np.vdot(init,init),1.)
    check(K[0] @ init,sqrt(p)*init)
    return h,p,init,K,V

def observer(s,U,C,controls):
    # Alice's s-state signal plus a two-state memory. Arbitrary coherent
    # changes on those systems between calls. The clock is never addressed.
    d = len(U)//s
    z = np.zeros((s,2,d,C.shape[1]),dtype=complex)
    z[0,0] = C
    for R in controls:
        z = (R @ z.reshape(2*s,-1)).reshape(z.shape)
        z = np.einsum('yaib,ijbc->yjac',U.reshape(s,d,s,d),z)
    M = z.reshape(2*s,-1)
    check(np.vdot(M,M),1.)
    return M @ adj(M)

def audit(name,s,U,C):
    unitary(U)
    d,r = C.shape  # C is a thin purification factor. C C* = rho.
    rho = C @ adj(C)
    check(np.trace(rho),1.)
    assert rank(rho)==r
    A = split(s,U)
    H = A[0] @ rho @ adj(A[0])
    p = np.trace(H).real
    assert p > TOL
    check(H,p*rho)
    # The gauge B is used for independent validation only, never by recover.
    B = np.linalg.pinv(C) @ A[0] @ C / sqrt(p)
    unitary(B)
    check(A[0] @ C,sqrt(p)*C @ B)
    leakage = sum(np.linalg.norm(A[y*s] @ C)**2 for y in range(1,s))
    check(leakage,1-p)
    assert leakage > .01
    labs = [[C]]
    sizes = [1]
    q = s*s
    for h in range(1,d*r+1):
        assert q**h <= 128, "use a smaller fixture, no large Gram matrix"
        labs.append(step(A,labs[-1]))
        G = gram(labs[-1])
        sizes.append(rank(G))
        assert sizes[-2] <= sizes[-1] <= d*r
        inferred = recover(s,G)
        if sizes[-1] != sizes[-2]:
            assert inferred is None
            continue
        break
    assert inferred is not None
    horizon,pfit,init,K,V = inferred
    check(p,pfit)
    assert h == horizon
    for l in range(h+1):
        H = G[::q**(h-l),::q**(h-l)]/p**(h-l)
        check(H,gram(labs[l]))
    # Identify the isometric change of coordinates only after the fit.
    def gauge(vs,n):
        L = np.linalg.matrix_power(adj(B),n)
        return columns([v @ L for v in vs])
    J = gauge(labs[-1],h) @ np.linalg.pinv(V,rcond=TOL)
    check(adj(J) @ J,np.eye(sizes[-1]))
    check(J @ init,C.ravel())
    # One-step intertwining on the ENTIRE reconstructed basis, sufficient
    # algebraically for all future lengths if the residuals were exactly zero.
    for a,k in zip(A,K):
        images = [a @ col.reshape(d,r) @ adj(B) for col in J.T]
        check(J @ k,columns(images))
    # Every amplitude at two held-out lengths, no further Gram matrix.
    vs = labs[-1]
    preds = list(V.T)
    total = 0
    for delta in (1,2):
        vs = step(A,vs)
        preds = step(K,preds)
        check(gauge(vs,h+delta),J @ columns(preds))
        total += len(vs)
    # At longer lengths explicitly compare the observer states without
    # using the gauge. Memory may carry information between any two calls.
    for depth in (h+1,h+4,h+12,2*h+21):
        controls = [random_unitary(2*s) for _ in range(depth)]
        actual = observer(s,U,C,controls)
        prediction = observer(s,joint(s,K),init[:,None],controls)
        check(actual,prediction)
    print("%s: s=%d d=%d r=%d p=%.3f ranks=%s Gram=%d held-out=%d" %
          (name,s,d,r,p,','.join(map(str,sizes)),len(G),total))
    return total

def dilation(A,s=2):
    # Prescribe only the herald block and complete it to a unitary.
    d = len(A)
    I = np.eye(d)
    U = np.eye(s*d,dtype=complex)
    U[:2*d,:2*d] = np.block([[A,root(I-A@adj(A))],
                              [root(I-adj(A)@A),-adj(A)]])
    U[d:,:] = random_unitary(d*(s-1)) @ U[d:,:]
    U[:,d:] = U[:,d:] @ random_unitary(d*(s-1))
    unitary(U)
    return U

def fixture(d,probs,p,s=2):
    # A nonuniform preparation permits a non-isometric herald. The
    # conjugate-similarity formula applies on its occupied support.
    r = len(probs)
    basis = random_unitary(d)
    C = basis[:,:r]*np.sqrt(probs)
    A = np.zeros((d,d),dtype=complex)
    A[:r,:r] = sqrt(p)*(np.sqrt(probs)[:,None]*random_unitary(r)/np.sqrt(probs))
    if d>r:
        A[r:,r:] = .71*random_unitary(d-r)
        A[0,r] = .08j
    A = basis @ A @ adj(basis)
    if d>r or len(set(probs))>1:
        assert np.linalg.norm(adj(A)@A-p*np.eye(d)) > .01
    return s,dilation(A,s),C

def conserved():
    # A single excitation can be exchanged. Occupation sum is constant.
    p = .36
    a,b = sqrt(p), -1j*sqrt(1-p)
    U = np.array([[1,0,0,0],[0,a,b,0],[0,b,a,0],[0,0,0,1]])
    N = np.diag([0,1,1,2])
    check(U@N,N@U)
    C = np.array([[0.],[1.]])
    return 2,U,C

def partial_span():
    # An abelian hidden algebra reaches a proper subspace of d*r.
    I = np.eye(3)
    D = np.diag(np.exp(2j*np.pi*np.arange(3)/3))
    a,b = sqrt(.6),sqrt(.4)
    U = np.block([[a*I,b*I],[b*D,-a*D]])
    return 2,U,I/sqrt(3)

def false_plateau():
    # Deterministic three-state counter, initially 0. Its first two
    # encounters apply H, its third XH. Recording 00 has probability 1/2
    # but takes the counter out of its initial state.
    eye = np.eye(3)
    H = np.array([[1,1],[1,-1]])/sqrt(2)
    X = np.array([[0,1],[1,0]])
    U = sum(np.kron(g,np.outer(eye[(j+1)%3],eye[j])) for j,g in enumerate((H,H,X@H)))
    unitary(U)
    C = eye[:,0:1]
    A = split(2,U)
    rho = C @ adj(C)
    post = A[0] @ rho @ adj(A[0])
    check(np.trace(post),.5)
    assert np.linalg.norm(post-.5*rho)>.5
    one = step(A,[C])
    two = step(A,one)
    G=gram(two)
    check(G[::4,::4]/.5,gram(one))
    h,p,init,K,V = recover(2,G)
    assert h==2 and len(init)==1
    check(p,.5)
    real3 = gram(step(A,two))
    fit3 = gram(step(K,list(V.T)))
    check(np.max(abs(real3-fit3)),.25)
    # Feed 0 twice and a balanced plus state last. Compare output 1.
    def last(U,C):
        state = C
        for g in (np.array([1.,0.]),np.array([1.,0.]),np.array([1.,1.])/sqrt(2)):
            block = split(2,U)
            state = np.vstack([(g[0]*block[2*y]+g[1]*block[2*y+1])@state for y in range(2)])
            assert state.shape[0] == len(U)
            # Fresh signal on next call. Keep prior labels as column indices.
            state = np.hstack(np.vsplit(state,2))
        return np.linalg.norm(state[:,state.shape[1]//2:])**2
    check(last(U,C),1.)
    check(last(joint(2,K),init[:,None]),0.)
    print("Control without a restored herald: ranks 1,1,1 and p=0.500 pass a false plateau.")
    print("Third call with a balanced input. Probability of output one is 1, inferred 0.")

if __name__=="__main__":
    print("Exact-expectation simulations. Seed 347206. Absolute tolerance 1e-9.")
    fixtures = [
        ("Mixed binary", fixture(2,[.5,.5],.42)),
        ("Biased binary", fixture(2,[.68,.32],.21)),
        ("Rank two of three", fixture(3,[.65,.35],.27)),
        ("Pure of three", fixture(3,[1.],.45)),
        ("Mixed ternary", fixture(2,[.5,.5],.35,3)),
        ("Number conserving", conserved()),
        ("Proper subspace", partial_span()),
        ("Product unitary", (2,np.kron(np.array([[1,1],[1,-1]])/sqrt(2),
                                         np.diag([1.,1j])),np.eye(2)/sqrt(2)))]
    counts = [audit(name,*args) for name,args in fixtures]
    print(sum(counts),"held-out amplitudes (one vector per history) and",len(counts)*4,
          "independent coherent-memory observer outputs.")
    false_plateau()
