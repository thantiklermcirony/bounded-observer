"""R437 common clock with a uniform waiting interval.
Python 3.11.9 and NumPy. Synthetic matrices, no external data.
Order of tensor factors is active, hidden, reference throughout.
"""
from math import pi, sqrt, sin
import numpy as np


I = np.eye(2)
X = np.array([[0.,1.],[1.,0.]])
Y = np.array([[0.,-1j],[1j,0.]])
Z = np.diag([1.,-1.])
TOL = 2e-10


def adj(A):
    return A.conj().T


def check(x,y):
    np.testing.assert_allclose(x,y,atol=TOL,rtol=TOL)


def unitary(spectrum,t):
    w,U = spectrum
    return (U*np.exp(1j*t*w))@adj(U)


def ave_active(A,d,h):
    return np.trace(A.reshape(d,h,d,h),axis1=0,axis2=2)/d


def kernel(A):
    w,Q = np.linalg.eigh(A)
    assert min(w) >= -TOL
    V = Q[:,w < TOL]
    return V@adj(V)


def generator_test(H,K):
    # Use the hidden Krylov conditions on the generator alone. With
    # L=Tr_active(H-K)/d, require (H-K-L)(active tensor L^j x)=0
    # on every active basis vector through j=h-1. Higher powers follow
    # by Cayley-Hamilton. Scaling L preserves these constraints.
    d,h = len(K),len(H)//len(K)
    D = H-np.kron(K,np.eye(h))
    L = ave_active(D,d,h)
    C = D-np.kron(np.eye(d),L)
    blocks = C.reshape(d,h,d,h).transpose(0,2,1,3).reshape(-1,h)
    B = L/max(1.,np.linalg.norm(L,2))
    stack = np.vstack([blocks@np.linalg.matrix_power(B,k) for k in range(h)])
    _,s,W = np.linalg.svd(stack,full_matrices=False)
    V = adj(W[s<TOL])
    P = V@adj(V)
    check(L@P,P@L)
    check(C@np.kron(np.eye(d),P),np.zeros_like(C))
    return P


def distinct(spectrum):
    # Merge all repeated eigenvalues before building the time Gram matrix.
    w,V = spectrum
    groups = np.split(np.arange(len(w)),np.where(np.diff(w)>1e-9)[0]+1)
    values = np.array([np.mean(w[g]) for g in groups])
    projectors = [V[:,g]@adj(V[:,g]) for g in groups]
    check(sum(projectors),np.eye(len(w)))
    return values,projectors


def spectral(G,J,R,T):
    vals,projs = distinct(np.linalg.eigh(G))
    check(sum(g*P for g,P in zip(vals,projs)),G)
    B = np.stack([R@P@J for P in projs])
    x = T*(vals[:,None]-vals[None,:])/2
    gram = np.exp(1j*x)*np.sinc(x/pi)
    smallest = min(np.linalg.eigvalsh(gram))
    assert smallest > TOL  # Only for the well-separated fixtures below.
    off = abs(gram-np.eye(len(vals)))
    majorant = np.minimum(1.,1/np.maximum(abs(x),1.))
    np.fill_diagonal(majorant,0.)
    assert np.all(off <= majorant+TOL)
    assert 1-max(majorant.sum(axis=1)) <= smallest+TOL
    D = np.einsum("kl,kai,laj->ij",gram,B.conj(),B)
    S = np.einsum("kai,kaj->ij",B.conj(),B)
    check(D,adj(D))
    assert min(np.linalg.eigvalsh(D-smallest*S)) >= -TOL
    check(kernel(D),kernel(S))
    return D,S,gram,smallest


def verify(label,H,K,T,expected,orthogonal=False):
    d,h = len(K),len(H)//len(K)
    E = np.eye(h)
    G = np.kron(H,np.eye(d))-np.kron(np.eye(d*h),K.T)
    J = np.kron(np.eye(d).reshape(-1,1),E)/sqrt(d)
    J = J.reshape(d,d,h,h).transpose(0,2,1,3).reshape(d*h*d,h)
    R = np.eye(len(G))-J@adj(J)
    check(adj(J)@J,E)
    check(R@J,np.zeros_like(J))
    D,S,gram,smallest = spectral(G,J,R,T)
    check(kernel(D),expected)
    check(generator_test(H,K),expected)
    L,F = adj(J)@G@J,R@G@J
    check(G@J,J@L+F)
    L /= max(1.,np.linalg.norm(L,2))
    krylov = np.vstack([F@np.linalg.matrix_power(L,k) for k in range(h)])
    check(kernel(adj(krylov)@krylov),expected)
    if orthogonal:
        check(gram,np.eye(len(gram)))
        check(D,S)
    # Independent Gauss-Legendre quadrature on [0,T] of actual joint
    # evolution and red readout. No spectral decomposition of G is used.
    eig_H,eig_K = np.linalg.eigh(H),np.linalg.eigh(K)
    nodes,weights = np.polynomial.legendre.leggauss(160)
    result = np.zeros_like(D)
    visits = []
    for t,w in zip(T*(nodes+1)/2,weights/2):
        forward = unitary(eig_H,-t)
        inverse = unitary(eig_K,t)
        out = np.kron(forward,inverse.T)@J
        fail = R@out
        result += w*adj(fail)@fail
        M = adj(J)@out
        check(M,ave_active(np.kron(inverse,E)@forward,d,h))
        check(M@expected,expected@M)
        check(adj(M)@M@expected,expected)
        visits.append((w,M))
    check(D,result)
    # Persistence on the same hidden state, including coherences between
    # exact and wrong sectors. Only the active-reference pair is fresh.
    seed = (1+1j*np.arange(h))/np.sqrt(1+np.arange(h)**2)
    seed /= np.linalg.norm(seed)
    state = np.outer(seed,seed.conj())
    plateau = np.trace(expected@state).real
    lam = np.linalg.eigvalsh(D)
    positive = lam[lam>TOL]
    gap = min(positive) if len(positive) else 0.
    for n in range(1,9):
        state = sum(w*M@state@adj(M) for w,M in visits)
        check(np.trace(expected@state),plateau)
        remaining = np.trace(state).real-plateau
        assert -TOL <= remaining <= (1-plateau)*(1-gap)**n+TOL
    print(f"{label:20s} {h:2d}    {len(gram):2d}      {smallest:.6f}     "
          f"{round(np.trace(expected).real):2d}       {gap:.6f}")
    return D,S,smallest


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    print("Uniform wait. Null dimension from first red effect and generator test.")
    print("case                  h   levels  min Gram   nullity    red gap or 0")
    K = (2*X-3*Y+6*Z)/14  # Eigenvalues +/-1/2. Transpose matters.
    H = np.kron(K,I)+np.kron(I,2*X)
    verify("matched motion",H,K,2*pi,I,True)
    # Omitting the reference transpose gives a positive red probability.
    wrong,_,_ = verify("wrong transpose",H,K.T,2*pi,0*I,True)
    assert np.trace(wrong).real/2 > .1
    # Two genuine spectator levels plus one wrong active Hamiltonian.
    h = 3
    V = np.exp(2j*pi*np.outer(np.arange(h),np.arange(h))/h)/sqrt(h)
    P = np.diag([0.,0.,1.])
    Q = np.kron(I,V)
    H = (np.kron(K,np.eye(h)-P)+np.kron(1.5*X,P)
         + np.kron(I,np.diag([-4.,0.,6.])))
    verify("rotated spectators",Q@H@adj(Q),K,2*pi,V@(np.eye(h)-P)@adj(V),True)
    # A genuinely noncommuting case with a strictly positive Gram margin.
    rng = np.random.default_rng(437)
    W,_ = np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))
    H = (W*np.array([0.,2.1,4.4,6.3]))@adj(W)
    assert np.linalg.norm(H@np.kron(K,I)-np.kron(K,I)@H) > .2
    D,S,minimum = verify("noncommuting",H,K,7.,0*I)
    assert minimum > .35 and min(np.linalg.eigvalsh(D)) > .2
    assert np.linalg.norm(D-S) > .01
    print(f"Noncommuting numerical gap bound from min Gram times min S {minimum*min(np.linalg.eigvalsh(S)):.6f}")

    # Integer phase windings alias at each integer wait. All odd windings
    # reverse X at time 1/2 relative to the candidate. The uniform red
    # probability on [0,1] is exactly the average of sin^2(pi*v*t), or 1/2.
    # Pell pairs u^2-2v^2=-1 also almost alias at sqrt(2).
    u,v = 1,1
    K = pi*Z
    for _ in range(3):
        H = K+2*pi*v*(I-Z)/2
        D,_,_ = verify(f"winding {v}",H,K,1.,np.zeros((1,1)),True)
        check(D,np.array([[.5]]))
        for t in (1.,2.):
            M = np.trace(unitary(np.linalg.eigh(K),t)@unitary(np.linalg.eigh(H),-t))/2
            check(abs(M),1.)
        actual = unitary(np.linalg.eigh(H),.5)
        proposed = unitary(np.linalg.eigh(K),.5)
        error = np.linalg.norm(actual@X@adj(actual)-proposed@X@adj(proposed))/sqrt(2)
        check(error,2.)
        check(u*u-2*v*v,-1)
        check(sin(pi*v*sqrt(2))**2,sin(pi/(u+v*sqrt(2)))**2)
        u,v = 3*u+4*v,2*u+3*v
    print("Odd windings, waits 1 and 2 miss completely. Half-time X error 2.")
    print("Uniform [0,1] detects each with probability 1/2.")
    print("All Gram, quadrature, hidden-sector and repeated-visit checks passed.")


if __name__ == "__main__":
    main()
